package calldataverifier

import (
	"math/big"
	"strings"

	"github.com/ethereum/go-ethereum/common"
)

// MidnightRollingConfig pins the exact rolling window, WAD-scaled incentives,
// and minimum debt to roll. All fields are unsigned decimal strings.
type MidnightRollingConfig struct {
	Start             string `json:"start"`
	End               string `json:"end"`
	IncentiveAtStart  string `json:"incentive_at_start"`
	IncentiveAtEnd    string `json:"incentive_at_end"`
	MinRollableAssets string `json:"min_rollable_assets"`
}

// MidnightRollingIntent describes a BlueFallbackRolling configuration change or
// roll. Market, BlueMarket, and Config must come from trusted inputs.
// Set-config requires Enabled; roll requires User and Assets.
type MidnightRollingIntent struct {
	CommonIntent
	Market     string                `json:"market"`
	BlueMarket string                `json:"blue_market"`
	Config     MidnightRollingConfig `json:"config"`
	Enabled    *bool                 `json:"enabled,omitempty"`
	User       string                `json:"user,omitempty"`
	Assets     string                `json:"assets,omitempty"`
}

func (i MidnightRollingIntent) calldataIntent() CommonIntent { return i.CommonIntent }

// UnmarshalJSON reads the exact Actions API field names.
func (i *MidnightRollingIntent) UnmarshalJSON(data []byte) error {
	type fields MidnightRollingIntent
	_, err := decodeIntent(data, (*fields)(i), &i.CommonIntent)
	return err
}

func verifyMidnightRolling(intent MidnightRollingIntent, calls []CalldataCall, chain Deployment) ([]DecodedCalldataCall, error) {
	var first *CalldataCall
	if len(calls) > 0 {
		first = &calls[0]
	}
	switch intent.Action {
	case "midnight.set_blue_fallback_rolling", "midnight.roll":
	default:
		return nil, callError("action", first)
	}
	if chain.BlueFallbackRolling == "" {
		return nil, &CalldataChainError{detail("blueFallbackRolling", first, nil)}
	}
	if intent.Action == "midnight.roll" {
		if len(calls) != 1 {
			return nil, callError("calls", first)
		}
		call, err := checkMidnightRoll(intent, calls[0], chain)
		if err != nil {
			return nil, err
		}
		return []DecodedCalldataCall{call}, nil
	}
	if intent.Enabled == nil {
		return nil, callError("enabled", first)
	}
	if len(calls) == 0 || len(calls) > 3 || (!*intent.Enabled && len(calls) != 1) {
		return nil, callError("calls", first)
	}
	checked, err := checkRollingAuthorizations(intent, calls[:len(calls)-1], chain)
	if err != nil {
		return nil, err
	}
	call, err := checkRollingSetConfig(intent, calls[len(calls)-1], chain)
	if err != nil {
		return nil, err
	}
	return append(checked, call), nil
}

func checkRollingAuthorizations(intent MidnightRollingIntent, calls []CalldataCall, chain Deployment) ([]DecodedCalldataCall, error) {
	checked := make([]DecodedCalldataCall, 0, len(calls)+1)
	for _, call := range calls {
		if err := expectZeroValue(call); err != nil {
			return nil, err
		}
		var abiName, function string
		switch {
		case sameAddress(call.To, chain.Midnight):
			abiName, function = "midnight", "setIsAuthorized"
		case sameAddress(call.To, chain.Blue):
			abiName, function = "blue", "setAuthorization"
		default:
			return nil, &CalldataTargetError{detail("to", &call, nil)}
		}
		decoded, err := decodeCall(call, defaultSnapshot.abis[abiName], false)
		if err != nil {
			return nil, err
		}
		if (len(checked) != 0 && (abiName == "midnight" || checked[0].FunctionName == "setAuthorization")) ||
			decoded.FunctionName != function || !decoded.Args[1].(bool) {
			return nil, callError("authorization", &call)
		}
		if !sameAddress(decoded.Args[0].(common.Address).Hex(), chain.BlueFallbackRolling) {
			return nil, &CalldataTargetError{detail("authorization.spender", &call, nil)}
		}
		if abiName == "midnight" {
			if err := recipient(decoded.Args[2].(common.Address), intent.Account, "on_behalf", call); err != nil {
				return nil, err
			}
		}
		checked = append(checked, decoded)
	}
	return checked, nil
}

func decodeRollingCall(call CalldataCall, chain Deployment, function string) (DecodedCalldataCall, error) {
	if err := target(call, chain.BlueFallbackRolling); err != nil {
		return DecodedCalldataCall{}, err
	}
	if err := expectZeroValue(call); err != nil {
		return DecodedCalldataCall{}, err
	}
	decoded, err := decodeCall(call, defaultSnapshot.abis["blueFallbackRolling"], false)
	if err == nil && decoded.FunctionName != function {
		return DecodedCalldataCall{}, callError("function", &call)
	}
	return decoded, err
}

func checkRollingConfig(config MidnightRollingConfig, call CalldataCall, args []any) error {
	fields := [...]string{"start", "end", "incentive_at_start", "incentive_at_end", "min_rollable_assets"}
	trusted := [...]string{config.Start, config.End, config.IncentiveAtStart, config.IncentiveAtEnd, config.MinRollableAssets}
	for index, key := range fields {
		field := "config." + key
		want, err := readUint(trusted[index], field, call)
		if err != nil {
			return err
		}
		if args[index].(*big.Int).Cmp(want) != 0 {
			return amountError(field, call)
		}
	}
	return nil
}

func checkRollingSetConfig(intent MidnightRollingIntent, call CalldataCall, chain Deployment) (DecodedCalldataCall, error) {
	decoded, err := decodeRollingCall(call, chain, "setConfig")
	if err != nil {
		return decoded, err
	}
	args := decoded.Args
	if err := recipient(args[0].(common.Address), intent.Account, "user", call); err != nil {
		return decoded, err
	}
	if !strings.EqualFold(common.Hash(args[1].([32]byte)).Hex(), intent.Market) {
		return decoded, &CalldataTargetError{detail("market", &call, nil)}
	}
	if !strings.EqualFold(common.Hash(args[2].([32]byte)).Hex(), intent.BlueMarket) {
		return decoded, &CalldataTargetError{detail("blue_market", &call, nil)}
	}
	if args[8].(bool) != *intent.Enabled {
		return decoded, callError("enabled", &call)
	}
	if err := checkRollingConfig(intent.Config, call, args[3:8]); err != nil {
		return decoded, err
	}
	start, end := args[3].(*big.Int), args[4].(*big.Int)
	atStart, atEnd := args[5].(*big.Int), args[6].(*big.Int)
	switch {
	case end.Cmp(start) <= 0:
		return decoded, amountError("config.end", call)
	case atStart.Cmp(atEnd) > 0:
		return decoded, amountError("config.incentive_at_start", call)
	case atEnd.Cmp(wad) > 0:
		return decoded, amountError("config.incentive_at_end", call)
	}
	return decoded, nil
}

func checkMidnightRoll(intent MidnightRollingIntent, call CalldataCall, chain Deployment) (DecodedCalldataCall, error) {
	decoded, err := decodeRollingCall(call, chain, "roll")
	if err != nil {
		return decoded, err
	}
	args := decoded.Args
	market := midnightContext{intent: MidnightMarketIntent{CommonIntent: intent.CommonIntent, Market: intent.Market}, chain: chain, call: call}
	if _, err := market.market(args[0]); err != nil {
		return decoded, err
	}
	if !strings.EqualFold(blueMarketID(converted[blueMarketParams](args[1])), intent.BlueMarket) {
		return decoded, &CalldataTargetError{detail("blue_market", &call, nil)}
	}
	if err := recipient(args[2].(common.Address), intent.User, "user", call); err != nil {
		return decoded, err
	}
	if err := checkRollingConfig(intent.Config, call, args[3:8]); err != nil {
		return decoded, err
	}
	assets, err := readUint(intent.Assets, "assets", call)
	if err != nil {
		return decoded, err
	}
	if args[8].(*big.Int).Cmp(assets) != 0 {
		return decoded, amountError("assets", call)
	}
	return decoded, nil
}
