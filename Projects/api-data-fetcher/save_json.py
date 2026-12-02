
import json

# Sample data representing extracted API records
selected_posts = [
    {
        "id": 1,
        "title": "First example post"
    },
    {
        "id": 2,
        "title": "Second example post"
    },
    {
        "id": 3,
        "title": "Third example post"
    }
]

try:
    # Save data into a JSON file
    with open("posts.json", "w") as file:
        json.dump(selected_posts, file, indent=4)

    print("Posts saved successfully!")

    # Read the saved JSON file
    with open("posts.json", "r") as file:
        saved_posts = json.load(file)

    print("\nSAVED POSTS:")
    print(saved_posts)

    print("\nTotal posts saved:", len(saved_posts))

except (OSError, json.JSONDecodeError) as error:
    print("Something went wrong:", error)