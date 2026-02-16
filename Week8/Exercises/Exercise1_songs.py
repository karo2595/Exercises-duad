
def open_and_print_songs(file_name):
    with open(file_name, "r", encoding = "utf-8") as file:
        lines = file.readlines()
    
    songs = []
    for line in lines:
        new_list = line.strip()
        songs.append(new_list)
    songs.sort()

    with open("sorted_file.txt", "w", encoding = "utf-8") as new_file:
        for song in songs:
            new_file.write(song + "\n")

open_and_print_songs("Dua_songs.txt")