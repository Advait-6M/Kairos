class AMIAError(Exception):
    """Base exception for all A-MIA errors."""
    pass

class AlpacaConnectionError(AMIAError):
    """Raised when there is an error connecting to Alpaca API."""
    pass

class TimesFMInferenceError(AMIAError):
    """Raised when TimesFM inference fails."""
    pass

class RiskViolationError(AMIAError):
    """Raised when a trade signal violates risk guardrails."""
    pass

class AnomalyDetected(AMIAError):
    """Raised when a signal or data point is logically impossible."""
    pass

