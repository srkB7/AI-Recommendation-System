# AI Recommendation System
# DecodeLabs Project 3

recommendations = {
    "movies": ["Inception", "Interstellar", "Avatar"],
    "music": ["Arijit Singh", "Taylor Swift", "Imagine Dragons"],
    "books": ["Python Programming", "Harry Potter", "The Alchemist"],
    "sports": ["Cricket", "Football", "Badminton"]
}

print("===================================")
print("     AI Recommendation System")
print("===================================")

print("\nAvailable Categories:")
for category in recommendations:
    print("-", category)

choice = input("\nEnter your favorite category: ").lower()

if choice in recommendations:
    print("\nRecommended Items:")
    for item in recommendations[choice]:
        print("-", item)
else:
    print("\nSorry! No recommendations available for this category.")
