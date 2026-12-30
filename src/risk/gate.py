"""Deterministic risk gate with enhanced checks including HMA and Volume Osc (v261)."""

from typing import Any, Dict, Tuple, List


class RiskGate:
    """Hard-coded risk rules. All signals must pass before any paper execution."""

    def __init__(self, max_heat: float = 0.10, anomaly_threshold: float = 0.20):
        self.max_heat = max_heat
        self.anomaly_threshold = anomaly_threshold

    def evaluate(
        self,
        signal: Dict[str, Any],
        portfolio_state: Dict[str, Any],
        market_context: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        reasons: List[str] = []

        if signal.get("action") == "hold":
            return True, []

        # Anomaly veto
        if market_context.get("anomaly_score", 0) > self.anomaly_threshold:
            reasons.append("anomaly_score_exceeded")

        # Heat check
        current_heat = portfolio_state.get("current_heat", 0)
        size_hint = signal.get("size_hint", 0)
        if current_heat + size_hint > self.max_heat:
            reasons.append("position_heat_exceeded")

        # Trend strength filters including Keltner/Donchian/HMA
        adx = market_context.get("adx", 0)
        if adx < 20 and signal.get("action") == "buy":
            reasons.append("weak_adx_for_entry")

        stoch_k = market_context.get("stoch_k", 50)
        if stoch_k > 85 and signal.get("action") == "buy":
            reasons.append("overbought_stochastic")

        ofi = market_context.get("ofi", 0.0)
        if ofi < -0.05 and signal.get("action") == "buy":
            reasons.append("negative_order_flow_imbalance")

        cvd = market_context.get("cvd", 1.0)
        if cvd < 0.95 and signal.get("action") == "buy":
            reasons.append("weak_cvd_buying_pressure")

        keltner_pos = market_context.get("keltner_position", 0.5)
        if keltner_pos > 0.9 and signal.get("action") == "buy":
            reasons.append("price_near_keltner_upper")

        donchian = market_context.get("donchian_breakout", 0.5)
        if donchian < 0.3 and signal.get("action") == "buy":
            reasons.append("weak_donchian_breakout")

        if not market_context.get("psar_bullish", False) and signal.get("action") == "buy":
            reasons.append("psar_not_bullish")

        if not market_context.get("hma_bullish", False) and signal.get("action") == "buy":
            reasons.append("hma_not_bullish")

        vol_osc = market_context.get("volume_osc", 0.0)
        if vol_osc < -0.05 and signal.get("action") == "buy":
            reasons.append("negative_volume_oscillator")

        cci = market_context.get("cci", 0)
        if abs(cci) > 200:
            reasons.append("extreme_cci")

        williams = market_context.get("williams_r", -50)
        if williams > -20 and signal.get("action") == "buy":
            reasons.append("overbought_williams_r")

        mfi = market_context.get("mfi", 50)
        if mfi > 80 and signal.get("action") == "buy":
            reasons.append("overbought_mfi")

        cmf = market_context.get("cmf", 0)
        if cmf < -0.05 and signal.get("action") == "buy":
            reasons.append("negative_cmf")

        # Liquidity
        if market_context.get("liquidity_usd", 0) < 100_000:
            reasons.append("insufficient_liquidity")

        approved = len(reasons) == 0
        return approved, reasons
