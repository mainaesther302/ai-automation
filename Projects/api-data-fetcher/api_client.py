
import requests

url = "https://jsonplaceholder.typicode.com/posts"
params = {"_limit": 10}

try:
    # Make GET request
    response = requests.get(url, params=params, timeout=10)

    # Check HTTP status
    response.raise_for_status()

    # Convert JSON to Python data
    data = response.json()

    # Create an empty list
    selected_posts = []

    # Loop through API data
    for post in data:

        # Extract selected fields
        selected_post = {
            "id": post['id'],
            "title": post['title']
        }

        # Add selected post to the list
        selected_posts.append(selected_post)

    # Display extracted information
    print("SELECTED POSTS:")
    print(selected_posts)

    # Count extracted records
    print("\nTotal posts extracted:", len(selected_posts))

    # Count retrieved records
    print("Total posts retrieved:", len(data))

except requests.exceptions.RequestException as error:
    print("Something went wrong:", error)