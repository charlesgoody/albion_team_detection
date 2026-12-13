import re

import requests

API_BASE = "https://gameinfo-sgp.albiononline.com/api/gameinfo"
TIMEOUT_SEC = 15
# Guild IDs returned by the API are URL-safe tokens; reject anything else so a
# malformed value cannot change which API path is requested.
_GUILD_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,64}$")




def get_guild_name(guild_name : str) -> str:
    headers = {
        'User-agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    }
    
    # Pass the name via params so it is URL-encoded (names with &, #, ? or
    # spaces would otherwise change the query).
    resp = requests.get(f"{API_BASE}/search", params={"q": guild_name},
                        headers=headers, timeout=TIMEOUT_SEC)
    if resp.status_code != 200:
        raise Exception("Failed to fetch guild name. Please check the guild name and try again.")
    guild_data = resp.json()
    for i in guild_data.get("guilds") or []:
        if guild_name == i.get("Name"):
            return i.get("Id")
        

def get_all_members(guild_id : str) -> list:
    headers = {
        'User-agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }

    if not guild_id:
        raise ValueError("Guild ID cannot be empty. Please provide a valid guild ID.")

    if not _GUILD_ID_RE.match(guild_id):
        raise ValueError("Unexpected guild ID format returned by the API.")

    search_url = f"{API_BASE}/guilds/{guild_id}/members"

    resp = requests.get(search_url, headers=headers, timeout=TIMEOUT_SEC)
    resp.raise_for_status()
    data = resp.json()
    player_list = [i.get("Name") for i in data]

    return player_list