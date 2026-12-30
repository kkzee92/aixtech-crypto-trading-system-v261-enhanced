"""Context redactor to prevent sensitive data leakage to agents (v261 enhanced)."""

from typing import Any, Dict
import re


class ContextRedactor:
    """Redacts sensitive keys and patterns from market snapshots and contexts."""

    SENSITIVE_KEYS = {
        "api_key", "secret", "password", "token", "private_key", "privkey",
        "binance_api_key", "binance_secret", "withdraw_address", "mnemonic", "seed", "phrase",
        "jwt", "bearer", "authorization", "wallet", "address", "privatekey", "seedphrase",
        "discord", "telegram", "bot_token", "nonce", "signature", "aws", "access_key",
        "private", "mnemonic", "seed_phrase", "hsm", "tee", "hardware_key"
    }

    def redact(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Return a redacted copy of the dictionary."""
        redacted = {}
        for k, v in data.items():
            key_lower = k.lower()
            if any(s in key_lower for s in self.SENSITIVE_KEYS):
                redacted[k] = "***REDACTED***"
            elif isinstance(v, str) and re.search(
                r"(sk-|pk_|api[_-]?key|secret|private|mnemonic|seed phrase|0x[a-fA-F0-9]{40}|eyJ[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+|bc1[a-z0-9]{25,39}|[1-9A-HJ-NP-Za-km-z]{32,44}|bot\d{8,}:[A-Za-z0-9_-]{30,}|[A-Za-z0-9]{20,}\.[A-Za-z0-9_-]{6}\.[A-Za-z0-9_-]{27}|AKIA[0-9A-Z]{16}|aws_secret|-----BEGIN (RSA |EC )?PRIVATE KEY-----|hsm_|tee_)",
                v, re.I
            ):
                # Expanded: ETH, BTC, Solana-like, JWT, Telegram, Discord, AWS keys, PEM private keys, HSM/TEE, etc.
                redacted[k] = "***REDACTED***"
            else:
                redacted[k] = v
        return redacted
