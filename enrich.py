import httpx

async def lookup(track_id: str, country: str = "ru") -> dict | None:
    async with httpx.AsyncClient(timeout=10) as c:
        r = await c.get("https://itunes.apple.com/lookup",
                        params={"id": track_id, "country": country})
        data = r.json()
        if data.get("resultCount", 0) == 0:
            return None
        a = data["results"][0]
        return {
            "track_id": str(a["trackId"]),
            "country": country,
            "name": a.get("trackName",""),
            "url": a.get("trackViewUrl",""),
            "icon": a.get("artworkUrl100",""),
            "version": a.get("version",""),
        }