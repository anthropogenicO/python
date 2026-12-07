#Program : proj06_Hasan.py
#Project No.: 6
#Author: Md Mridul Hasan
#Lab CS-1110-545 
#Descr: read movie data into a dictionary and use sets to search movie actors and find co-actors.


#each movie will be a key and its actrs will be stored in a set
movie_dictionary = {}


def read_file():
    #clear old data in case it's called more than one time
    movie_dictionary.clear()

    movie_file = open("movies.txt", "r")

    #make list from each line and send it to build_dictionary
    for one_line in movie_file:
        movie_list = one_line.strip().split(",")

        #remove the extra spaces around every name
        for index in range(len(movie_list)):
            movie_list[index] = movie_list[index].strip()

        build_dictionary(movie_list)

    movie_file.close()


def build_dictionary(movie_list):
    #first item is the actor and the rest are movie names so
    actor_name = movie_list[0]

    for index in range(1, len(movie_list)):
        movie_name = movie_list[index]

        #a new set where this movie is not in the dictionary yet
        if movie_name not in movie_dictionary:
            movie_dictionary[movie_name] = set()

        movie_dictionary[movie_name].add(actor_name)


def search():
    valid_search = False

    #repeat till two real movie names and a valid operator are entered
    while not valid_search:
        search_query = input("Enter two movies separated by ( &, | , ^): ")

        #put spaces around the operators so the input can be checked as a list
        search_words = search_query.replace("&", " & ")
        search_words = search_words.replace("|", " | ")
        search_words = search_words.replace("^", " ^ ").split()

        #try each operator in the input and check both sides as movie names
        for index in range(len(search_words)):
            if search_words[index] in ["&", "|", "^"]:
                first_movie = " ".join(search_words[:index])
                second_movie = " ".join(search_words[index + 1:])

                if (first_movie in movie_dictionary and
                        second_movie in movie_dictionary):
                    set_operator = search_words[index]
                    valid_search = True
                    break

        if not valid_search:
            print("Wrong Input. Re-enter.")

    #use the operator that the user entered on two actor sets
    if set_operator == "|":
        result = (movie_dictionary[first_movie] |
                  movie_dictionary[second_movie])
    elif set_operator == "&":
        result = (movie_dictionary[first_movie] &
                  movie_dictionary[second_movie])
    else:
        result = (movie_dictionary[first_movie] ^
                  movie_dictionary[second_movie])

    print("Search Query : ", search_query)
    print(result)


def find_co_actors(actor_name):
    co_actors = set()

    #find every movie for this actor nd combine all actors from those movies
    for movie_name in movie_dictionary:
        if actor_name in movie_dictionary[movie_name]:
            co_actors = co_actors | movie_dictionary[movie_name]

    #the actor shouldn't be included in his own co-actor set
    if actor_name in co_actors:
        co_actors.remove(actor_name)

    print(f"{actor_name} Co-actors:")
    print(co_actors)


def main():
    try:
        read_file()
    except FileNotFoundError:
        print("Error: movies.txt was not found.")
        return

    while True:
        print("Menu:")
        print("a. Enter two movies separated by ( &, | , ^)")
        print("b. Enter a name of an actor and find his/her co-actors")
        print("c. Exit")
        choice = input("Enter your choice (a/b/c): ")

        #only the three menu letters are accepted
        while choice not in ["a", "b", "c", f"A", "B", "C"]:
            print("Wrong Input. Re-enter.")
            choice = input("Enter your choice (a/b/c): ")

        if choice == "a" or choice == "A":
            print()
            search()
            print()
        elif choice == "b" or choice == "B":
            print()
            actor_name = input("Enter an actor name: ")
            find_co_actors(actor_name)
            print()
        else:
            print("\nExiting the program.")
            break


if __name__ == "__main__":
    main()
