from train import Train, Wagon, WagonType

def validate_train(train: Train) -> bool:
    wagons = list(train)

    if not wagons:
        return False

    locomotive_count = 0
    locomotive_positions = []
    sleeping_positions = []
    dining_positions = []
    last_passenger_index = -1

    for i, wagon in enumerate(wagons):
        if wagon.type == WagonType.LOCOMOTIVE:
            locomotive_count += 1
            locomotive_positions.append(i)

        elif wagon.type == WagonType.PASSENGER_SLEEPING:
            sleeping_positions.append(i)
            last_passenger_index = i

        elif wagon.type == WagonType.PASSENGER_DINING:
            dining_positions.append(i)
            last_passenger_index = i

        elif wagon.type == WagonType.PASSENGER_SEAT:
            last_passenger_index = i

    # Regel 1: Lokomotiver
    # For tog med 10 eller færre vogne: lokomotiv i én ende, godsvogne i modsatte ende
    # For tog med flere end 10 vogne: lokomotiv i BEGGE ender, godsvogne i modsatte ende af siddevogne
    if len(wagons) <= 10:
        # Skal have mindst ét lokomotiv
        if locomotive_count == 0:
            return False
        # Lokomotiver skal være i enderne (først eller sidst)
        for pos in locomotive_positions:
            if pos != 0 and pos != len(wagons) - 1:
                return False
        # For tog ≤10 vogne: hvis der er godsvogne, skal lokomotiv og godsvogne være i modsatte ender
        freight_positions = [i for i, w in enumerate(wagons) if w.type == WagonType.FREIGHT]
        if freight_positions and locomotive_positions:
            # Check om lokomotiv er i start og godsvogne er i slutning, eller omvendt
            loco_at_start = 0 in locomotive_positions
            loco_at_end = (len(wagons) - 1) in locomotive_positions
            freight_at_start = 0 in freight_positions
            freight_at_end = (len(wagons) - 1) in freight_positions

            # De skal være i modsatte ender
            if not ((loco_at_start and freight_at_end) or (loco_at_end and freight_at_start)):
                return False
    else:
        # Tog med flere end 10 vogne SKAL have lokomotiv både først OG sidst
        if 0 not in locomotive_positions or (len(wagons) - 1) not in locomotive_positions:
            return False

    # Regel 2: Passagervogne skal være før godsvogne
    # Toget kan læses fra begge retninger - hvis lokomotiv er først,
    # skal passagervogne komme før godsvogne. Hvis lokomotiv er sidst,
    # skal godsvogne komme før passagervogne (læst fra lokomotiv-enden).
    # Vi checker begge retninger

    # Check fremad retning
    freight_found = False
    valid_forward = True
    for wagon in wagons:
        if wagon.type == WagonType.FREIGHT:
            freight_found = True
        elif wagon.type in [WagonType.PASSENGER_SEAT, WagonType.PASSENGER_SLEEPING, WagonType.PASSENGER_DINING]:
            if freight_found:
                valid_forward = False
                break

    # Check baglæns retning
    freight_found = False
    valid_backward = True
    for wagon in reversed(wagons):
        if wagon.type == WagonType.FREIGHT:
            freight_found = True
        elif wagon.type in [WagonType.PASSENGER_SEAT, WagonType.PASSENGER_SLEEPING, WagonType.PASSENGER_DINING]:
            if freight_found:
                valid_backward = False
                break

    # Mindst én retning skal være valid
    if not valid_forward and not valid_backward:
        return False

    # Regel 3: Sengevogne
    # Hvis der er flere end én sengevogn, skal de ligge i forlængelse af hinanden
    if len(sleeping_positions) > 1:
        for i in range(len(sleeping_positions) - 1):
            if sleeping_positions[i+1] - sleeping_positions[i] != 1:
                return False

    # Regel 4: Spisevogne
    # Hvis der er en spisevogn, skal det være muligt at gå til den fra alle siddevogne
    # uden at krydse en sengevogn
    if dining_positions:
        for dining_pos in dining_positions:
            # Check om spisevognen kan nås fra alle siddevogne
            for i, wagon in enumerate(wagons):
                if wagon.type == WagonType.PASSENGER_SEAT:
                    # Check om der er sengevogne mellem siddevogn og spisevogn
                    min_pos = min(i, dining_pos)
                    max_pos = max(i, dining_pos)
                    for j in range(min_pos + 1, max_pos):
                        if wagons[j].type == WagonType.PASSENGER_SLEEPING:
                            return False

    # Regel 5: Godsvogne skal være bag alle passagervogne
    # (allerede checket i regel 2)

    return True