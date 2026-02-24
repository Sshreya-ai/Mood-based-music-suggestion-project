songs = [
    {"name": "Song A", "mood": "happy", "energy": 8, "duration": 4, "language": "hindi"},
    {"name": "Song B", "mood": "sad", "energy": 3, "duration": 5, "language": "english"},
    {"name": "Song C", "mood": "energetic", "energy": 9, "duration": 3, "language": "hindi"},
    {"name": "Song D", "mood": "calm", "energy": 2, "duration": 6, "language": "english"},
    {"name": "Song E", "mood": "happy", "energy": 7, "duration": 4, "language": "english"},
]

def calculate_score(song, mood, time_available, language):
    score = 0
    
    # Mood match
    if song["mood"] == mood:
        score += 50
    
    # Energy preference
    if mood == "energetic":
        score += song["energy"] * 3
    elif mood == "calm":
        score += (10 - song["energy"]) * 3
    
    # Language match
    if song["language"] == language:
        score += 20
    
    # Time fit
    if song["duration"] <= time_available:
        score += 10
    
    return score

def recommend():
    mood = input("Enter mood (happy/sad/energetic/calm): ").lower()
    time_available = int(input("Available time in minutes: "))
    language = input("Preferred language: ").lower()
    
    scored_songs = []
    
    for song in songs:
        score = calculate_score(song, mood, time_available, language)
        scored_songs.append((song["name"], score))
    
    scored_songs.sort(key=lambda x: x[1], reverse=True)
    
    print("\n🎵 Recommended Songs:")
    for name, score in scored_songs[:3]:
        print(f"{name} (Score: {score})")

recommend()
