import config

print(f"App name: {config.APP_NAME}")
print(f"Search limit: {config.DEFAULT_SEARCH_LIMIT}")
print(f"Debug mode: {config.DEBUG_MODE}")
print(f"API key loaded: {'Yes' if config.LISTEN_NOTES_API_KEY else 'No'}")
print(f"API key value: {config.LISTEN_NOTES_API_KEY}")