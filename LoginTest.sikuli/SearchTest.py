# Search Test

wait(2)

# Click search field
click("Images/SEARCH_FIELD.png.png")

wait(2)
# Type product name
type("Apple")
type(Key.ENTER)


# Wait for search results
wait(3)

# Check if Apple product appears
if exists("Images/APPLE_RESULT.png", 5):
    print("Search Test Passed!")
else:
    print("Search Test Failed!")