def get_number_video_games (): 
    number_video_games = int(input("Specify the total number of video games: " ))
    if number_video_games == 0:
        print("No video games to save. Program ended.")
        return

    return number_video_games


def create_video_games_list (): 
    total_video_games = get_number_video_games()
    if total_video_games is None:
        return
    
    video_games = []
    counter = 1
    
    while counter <= total_video_games:
        name = input ("Type the video game name: ")
        genre = input("Type the genre of the video game: ")
        developer = input("Type the developer of the video game: ")
        clasification = input("Type the ESRB classification of the video game: ")

        video_game = {
            "name": name,
            "genre": genre,
            "developer": developer,
            "esrb_category": clasification
        }

        video_games.append(video_game)

        counter += 1

    return video_games

# print(create_video_games_list ())

import csv

def save_video_games(file_path, data):
    # Abrimos el archivo en modo escritura ('w')
    # Usamos newline='' para que no se agreguen líneas en blanco entre registros
    with open(file_path, 'w', encoding='utf-8', newline='') as file:

        # Obtenemos los nombres de las columnas con las llaves del primer registro
        headers = data[0].keys()

        # Inicializamos el escritor indicando el archivo destino y los encabezados
        writer = csv.DictWriter(file, fieldnames=headers, delimiter='\t')

        # Escribimos la primera fila en el documento con los títulos
        writer.writeheader()

        # Insertamos la lista completa de nuestras series
        writer.writerows(data)

video_games = create_video_games_list()
if video_games is not None:
        save_video_games(r'C:\Users\marij\OneDrive\Documentos\Cursos\Lyfter\4. Basic Python\8. CSV Handling\video_games_list2.csv', video_games)
        