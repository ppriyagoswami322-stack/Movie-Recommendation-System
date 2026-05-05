# Simple Recommendation System in Python


# List of movies

movies = {
    "Action":  ["KFG", "War", "Pathaan"],
    "Comedy":  ["Bhool Bhulaiyaa", "Hera Pheri", "Welcome"],
    "Horror":  ["Stress", "1920", "The Nun"],
    "Romance": ["Aashiqui 2", "DDLJ", "Kabir Singh"]

}

# Taking user choice 

print("Movie Categories:")
print("1. Action")
print("2. Comedy")
print("3. Horror")
print("4. Romance")


choice = input("Enter your favorite category: ")



# Recommendation logie
if choice in movies:
    print("\nRecommended movies:")

    for movie in movies[choice]:
        print(movie)

else:
    print("Category not found")
