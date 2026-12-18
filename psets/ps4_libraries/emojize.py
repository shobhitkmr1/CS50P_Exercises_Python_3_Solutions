EMOJIS = {
    ":1st_place_medal:": "🥇",
    ":2nd_place_medal:": "🥈",
    ":3rd_place_medal:": "🥉",
    ":candy:": "🍬",
    ":check_mark:": "✔️",
    ":clap:": "👏",
    ":coffee:": "☕",
    ":cookie:": "🍪",
    ":earth_africa:": "🌍",
    ":earth_americas:": "🌎",
    ":earth_asia:": "🌏",
    ":fire:": "🔥",
    ":grinning:": "😀",
    ":heart:": "❤️",
    ":ice_cream:": "🍨",
    ":money_bag:": "💰",
    ":moneybag:": "💰",
    ":red_heart:": "❤️",
    ":robot:": "🤖",
    ":rocket:": "🚀",
    ":smile:": "😄",
    ":snake:": "🐍",
    ":star:": "⭐",
    ":thumbs_up:": "👍",
    ":thumbsup:": "👍",
    ":wave:": "👋",
}


def emojize(text):
    for code, icon in EMOJIS.items():
        text = text.replace(code, icon)
    return text


def main():
    text = input("Input: ")
    print("Output:", emojize(text))


if __name__ == "__main__":
    main()
