from train import Train, Wagon, WagonType
from train_validator import validate_train
from linked_list import MyLinkedList

def fix_train(train: Train) -> Train:
    if validate_train(train):
        return train

    wagons = list(train)

    locomotives = []
    passenger_seats = []
    passenger_sleeping = []
    passenger_dining = []
    freight = []

    # Kategoriser vognene
    for wagon in wagons:
        if wagon.type == WagonType.LOCOMOTIVE:
            locomotives.append(wagon)
        elif wagon.type == WagonType.PASSENGER_SEAT:
            passenger_seats.append(wagon)
        elif wagon.type == WagonType.PASSENGER_SLEEPING:
            passenger_sleeping.append(wagon)
        elif wagon.type == WagonType.PASSENGER_DINING:
            passenger_dining.append(wagon)
        elif wagon.type == WagonType.FREIGHT:
            freight.append(wagon)

    # Beregn total antal vogne (inklusiv lokomotiver)
    total_wagons = len(locomotives) + len(passenger_seats) + len(passenger_sleeping) + len(passenger_dining) + len(freight)

    # Opret nyt tog med korrekt rækkefølge
    fixed_train = Train()

    # For tog med >10 vogne, skal vi have lokomotiv i begge ender
    if total_wagons > 10:
        # Sørg for at vi har mindst 2 lokomotiver
        while len(locomotives) < 2:
            locomotives.append(Wagon(WagonType.LOCOMOTIVE))
            total_wagons += 1

        # Tilføj første lokomotiv
        fixed_train.add_wagon(locomotives[0])

        # Tilføj passagervogne
        for wagon in passenger_seats:
            fixed_train.add_wagon(wagon)
        for wagon in passenger_dining:
            fixed_train.add_wagon(wagon)
        for wagon in passenger_sleeping:
            fixed_train.add_wagon(wagon)

        # Tilføj godsvogne
        for wagon in freight:
            fixed_train.add_wagon(wagon)

        # Tilføj andet lokomotiv til sidst
        fixed_train.add_wagon(locomotives[1] if len(locomotives) > 1 else Wagon(WagonType.LOCOMOTIVE))

        # Tilføj eventuelle ekstra lokomotiver (hvis der var flere end 2)
        for i in range(2, len(locomotives)):
            fixed_train.add_wagon_first(locomotives[i])
    else:
        # For tog ≤10 vogne: lokomotiv i én ende, godsvogne i modsatte ende
        # Sørg for at vi har mindst 1 lokomotiv
        if not locomotives:
            locomotives.append(Wagon(WagonType.LOCOMOTIVE))

        # Tilføj lokomotiv først
        fixed_train.add_wagon(locomotives[0])

        # Tilføj passagervogne
        for wagon in passenger_seats:
            fixed_train.add_wagon(wagon)
        for wagon in passenger_dining:
            fixed_train.add_wagon(wagon)
        for wagon in passenger_sleeping:
            fixed_train.add_wagon(wagon)

        # Tilføj godsvogne til sidst
        for wagon in freight:
            fixed_train.add_wagon(wagon)

        # Tilføj eventuelle ekstra lokomotiver
        for i in range(1, len(locomotives)):
            fixed_train.add_wagon_first(locomotives[i])

    return fixed_train

def count_iterations(train: Train) -> int:
    """Tæller hvor mange gange fix_train skal køres for at toget bliver korrekt"""
    iterations = 0
    current_train = train

    while not validate_train(current_train) and iterations < 100:
        current_train = fix_train(current_train)
        iterations += 1

    return iterations