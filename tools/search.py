from ddgs import DDGS


def web_search(query):
    try:
        results = []
        with DDGS() as ddgs:
            search_results = ddgs.text(query, max_results=3)
            for result in search_results:
                results.append(
                    {
                        "title": result.get("title"),
                        "link": result.get("href"),
                        "snippet": result.get("body"),
                    }
                )
        return results
    except Exception as e:
        return {"error": str(e)}
