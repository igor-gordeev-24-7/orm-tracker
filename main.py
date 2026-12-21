from fastapi import FastAPI
import random

app = FastAPI(title="Board Games API")

games = [
    {"id": 1, "title": "Каркассон", "genre": "strategy", "players": 4, "rating": 8.2, "available": True},
    {"id": 2, "title": "Кодовые имена", "genre": "party", "players": 8, "rating": 7.8, "available": True},
    {"id": 3, "title": "Шерлок Холмс", "genre": "detective", "players": 5, "rating": 8.7, "available": False},
    {"id": 4, "title": "Цитадели", "genre": "strategy", "players": 7, "rating": 8.0, "available": True},
    {"id": 5, "title": "Декодер", "genre": "party", "players": 8, "rating": 8.4, "available": False},
]

publishers = [
    {"id": 1, "name": "Мир игр", "country": "Россия"},
    {"id": 2, "name": "Board Studio", "country": "Германия"},
    {"id": 3, "name": "Play House", "country": "Польша"},
]

reviews = {
    1: [
        {"id": 1, "author": "Анна", "text": "Отличная игра"},
        {"id": 2, "author": "Олег", "text": "Интересно играть компанией"},
    ],
    2: [
        {"id": 1, "author": "Мария", "text": "Весёлая игра"},
    ],
}

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "API работает"}

@app.get("/publishers")
def get_publishers():
    return publishers

@app.get("/games/recommendation")
def get_game_recommendation(
    genre: str | None = None,
    players: int | None = None,
):
    result = [game for game in games if game["available"]]

    if genre is not None:
        result = [game for game in result if game["genre"] == genre]

    if players is not None:
        result = [game for game in result if game["players"] == players]

    if not result:
        return {"message": "Подходящих игр не найдено"}

    return random.choice(result)

@app.get("/games/stats")
def get_games_stats():
    total = len(games)
    available_count = sum(1 for game in games if game["available"])
    unavailable_count = total - available_count

    average_rating = (
        sum(game["rating"] for game in games) / total
        if total > 0
        else 0
    )

    return {
        "total": total,
        "available": available_count,
        "unavailable": unavailable_count,
        "average_rating": round(average_rating, 2),
    }

@app.get("/games/{game_id}")
def get_game_by_id(game_id: int):
    for game in games:
        if game["id"] == game_id:
            return game

    return {"error": "Игра не найдена"}

@app.get("/publishers/{publisher_id}")
def get_publishers_by_id(publisher_id: int):
    for publisher in publishers:
        if publisher["id"] == publisher_id:
            return publisher

    return {"error": "Писатель не найден"}

@app.delete("/games/{game_id}")
def delete_game(game_id: int):
    for game in games:
        if game["id"] == game_id:
            games.remove(game)
            return {"message": "Игра удалена", "game": game}

    return {"error": "Игра не найдена"}

@app.get("/games/{game_id}/reviews")
def get_game_reviews(game_id: int):
    return reviews.get(game_id, [])

@app.get("/games")
def get_games(
        limit: int = 10,
        genre: str | None = None,
        available: bool | None = None,
        rating_gte: float | None = None,
        q: str | None = None,
        players_gte: int | None = None,
        players_lte: int | None = None,
        sort_by: str | None = None,
        order: str | None = None,
):
    result = games

    if genre is not None:
        result = [games for game in games if game["genre"] == genre]

    if available is not None:
        result = [game for game in result if game["available"] == available]

    if rating_gte is not None:
        result = [game for game in result if game["rating"] >= rating_gte]

    if q is not None:
        q_lower = q.lower()
        result = [game for game in result if q_lower in game["title"].lower()]

    if players_gte is not None:
        result = [game for game in result if game["players"] >= players_gte]

    if players_lte is not None:
        result = [game for game in result if game["players"] <= players_lte]

    allowed_sort_fields = {"title", "rating", "players"}

    if sort_by is not None:
        if sort_by not in allowed_sort_fields:
            return {"error": f"Сортировка по '{sort_by}' не поддерживается. Доступно: {sorted(allowed_sort_fields)}"}

        if order not in {"asc", "desc"}:
            return {"error": "Параметр order должен быть 'asc' или 'desc'"}

        reverse = order == "desc"
        result = sorted(result, key=lambda game: game[sort_by], reverse=reverse)

    return result[:limit]

@app.delete("/publishers/{publisher_id}")
def delete_publisher(publisher_id: int):
    for publisher in publishers:
        if publisher["id"] == publisher_id:
            publishers.remove(publisher)
            return {"message": "Издатель удалён", "publisher": publisher}

    return {"error": "Издатель не найден"}

@app.get("/games/{game_id}/reviews/{review_id}")
def get_game_review(game_id: int, review_id: int):
    game_reviews = reviews.get(game_id, [])

    for review in game_reviews:
        if review["id"] == review_id:
            return review

    return {"error": "Отзыв не найден"}

