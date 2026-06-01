@router.get("/models")
def get_models():
    import requests

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}"
    }

    response = requests.get(
        "https://openrouter.ai/api/v1/models",
        headers=headers
    )

    return response.json()