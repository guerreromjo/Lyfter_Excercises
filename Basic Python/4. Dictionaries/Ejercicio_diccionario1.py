#1. Cree un diccionario que guarde la siguiente información sobre un hotel:
# nombre
# numero_de_estrellas
# habitaciones
# El value del key de habitaciones debe ser una lista, y cada habitación debe tener la siguiente información:
# numero
# piso
# precio_por_noche

hotel_information = {
    'name' : 'Milito Hotel',
    'number_of_stars' : 5,
    'rooms' : [
        {
            'number' : 1,
            'floor' : 1,
            'price_per_night' : 1000,
        },
        { 
            'number' : 2,
            'floor' : 1,
            'price_per_night' : 1150,
        }
    ]
}