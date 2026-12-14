import gzip
import json
import random


## Card Loading Functions ##
def load_cardset() -> list:
    with gzip.open("data/oracle-cards-20261214100159.jsonl.gz") as datafile:
        full_data = [json.loads(line) for line in datafile]
    return full_data


def card_is_legal(card_dic: dict) -> bool:
    # removes fully banned cards and Un-set cards with rules that are too weird
    return "legal" in card_dic["legalities"].values()


def card_is_creature(card_dic: dict) -> bool:
    if (
        "Creature" in card_dic["type_line"]
        and "Token" not in card_dic["type_line"]
        and "normal" in card_dic["layout"]
    ):
        return True
    else:
        return False


def card_is_valid_creature(card_dic: dict) -> bool:
    return card_is_creature(card_dic) and card_is_legal(card_dic)


def get_all_creatures(full_data: list) -> dict:
    creatures = []
    for card in full_data:
        if card_is_valid_creature(card):
            creatures.append(card)
    return creatures


## CMC Finding Functions
def find_highest_cmc_in_card_list(card_list: list) -> int:
    highest_num = 0
    for card in card_list:
        if card["cmc"] > highest_num:
            highest_num = card["cmc"]
    return int(highest_num)


def split_cardset_by_cmc(card_list: list, highest_cmc: int) -> dict:
    split_cards = {}
    # Init dict
    for x in range(highest_cmc + 1):
        split_cards[x] = []

    for card in card_list:
        split_cards[card["cmc"]].append(card)

    return split_cards


def get_random_card_by_cmc(split_card_dict: dict, cmc: int) -> dict:
    list_length = len(split_card_dict[cmc])
    roll = random.randrange(0, list_length)

    return split_card_dict[cmc][roll]


# Print Card Info
def print_card_info(card: dict) -> None:
    print(f"{card["name"]} -- {card["mana_cost"]}")
    print(f"{card["type_line"]}")
    print("----------------------")
    print(f"{card["oracle_text"]}")
    print("----------------------")
    print(f"{card["power"]}/{card["toughness"]}")


def print_random_card(cardset: dict, cmc: int):
    # Get random card
    random_card = get_random_card_by_cmc(cardset, cmc)
    print_card_info(random_card)


def attempt_get_card(cardset: dict, cmc: int, highest_cmc: int):
    if cmc > highest_cmc:
        print("Chosen value higher then higest cmc in cardset")
        return False

    if len(cardset[cmc]) == 0:
        print("No creature exists at this cmc")
        return False

    print_random_card(cardset, cmc)


def main():
    to_quit = False

    # Data Load
    full_cardset = load_cardset()
    all_creatures = get_all_creatures(full_cardset)

    # Get highest CMC, then split creature list by CMC
    highest_cmc = find_highest_cmc_in_card_list(all_creatures)
    creatures_split_by_cmc = split_cardset_by_cmc(all_creatures, highest_cmc)

    while to_quit == False:
        value_to_get = input("Insert CMC: ")

        match value_to_get:
            case num if value_to_get.isdigit():
                attempt_get_card(creatures_split_by_cmc, int(value_to_get), highest_cmc)
            case "q":
                to_quit = True
            case _:
                continue


if __name__ == "__main__":
    main()
