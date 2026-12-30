"""Alts momentum strategy with liquidity ranking, OFI/CVD, and Volume Osc (v261)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rel_strength = market_snapshot.get("relative_strength_btc", 1.0)
        ofi = market_snapshot.get("ofi", 0)
        cvd = market_snapshot.get("cvd", 1.0)
        vol_osc = market_snapshot.get("volume_osc", 0.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)
        donchian = market_snapshot.get("donchian_breakout", 0.5)
        regime = market_snapshot.get("regime", "unknown")

        action = "hold"
        confidence = 0.0
        size_hint = 0.0
        rationale = "Alts: insufficient momentum or liquidity."

        if rel_strength > 1.05 and ofi > 0.08 and cvd > 1.05 and vol_osc > 0.1 and liquidity > 500_000 and donchian > 0.4:
            action = "buy"
            confidence = 0.58 if regime == "trending" else 0.42
            size_hint = 0.018 if regime == "trending" else 0.008
            rationale = "Strong relative strength to BTC with positive OFI/CVD/Volume Osc and Donchian support."
        elif rel_strength < 0.95 or ofi < -0.1 or vol_osc < -0.15 or liquidity < 100_000:
            action = "sell"
            confidence = 0.65
            size_hint = 0.012
            rationale = "Weak relative strength, negative flow, or low liquidity."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"rel_strength": rel_strength, "ofi": ofi, "vol_osc": vol_osc, "version": "v261"},
        }
