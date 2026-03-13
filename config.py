# config.py

class Config:
    """
    Configuration class for the AuroraApexPlatform.

    This class provides a centralized place to store and retrieve configuration
    settings for the system. It includes settings for databases, APIs, and other
    critical parameters.
    """

    def __init__(self):
        """
        Initialize the configuration object. This method can be overridden
        to set specific configuration values based on different environments
        like development, testing, and production.
        """
        pass

    @property
    def DATABASE_URI(self):
        """
        URI for the database connection.

        Returns:
            str: The database URI.
        """
        return "sqlite:///app.db"

    @property
    def SECRET_KEY(self):
        """
        Secret key for security purposes.

        Returns:
            str: The secret key.
        """
        return "your_secret_key_here"

    @property
    def API_KEY(self):
        """
        API key for external services.

        Returns:
            str: The API key.
        """
        return "your_api_key_here"

    @property
    def MAX_RETRIES(self):
        """
        Maximum number of retries for external API calls.

        Returns:
            int: The maximum number of retries.
        """
        return 5

    @property
    def CODE_REVIEW_ENABLED(self):
        """
        Whether code review is enabled.

        Returns:
            bool: Whether code review is enabled.
        """
        return True

    @property
    def RECOMMENDATION_ENABLED(self):
        """
        Whether recommendation system is enabled.

        Returns:
            bool: Whether recommendation system is enabled.
        """
        return True

    @property
    def PROJECT_MONITORING_ENABLED(self):
        """
        Whether project monitoring is enabled.

        Returns:
            bool: Whether project monitoring is enabled.
        """
        return True

# End of config.py