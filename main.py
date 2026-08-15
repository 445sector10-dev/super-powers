def on_on_chat():
    mobs.apply_effect(NIGHT_VISION, mobs.target(NEAREST_PLAYER), 10, 1)
    gameplay.time_set(gameplay.time(MIDNIGHT))
player.on_chat("night", on_on_chat)

def on_on_chat2():
    mobs.apply_effect(LEVITATION, mobs.target(LOCAL_PLAYER), 10, 1)
player.on_chat("fly", on_on_chat2)

def on_on_chat3():
    mobs.apply_effect(FIRE_RESISTANCE, mobs.target(NEAREST_PLAYER), 10, 1)
    blocks.fill(FIRE, pos(-5, 0, -5), pos(5, 0, 5), FillOperation.REPLACE)
player.on_chat("run", on_on_chat3)

def on_item_interacted_apple():
    mobs.apply_effect(SPEED, mobs.target(NEAREST_PLAYER), 10, 1)
player.on_item_interacted(APPLE, on_item_interacted_apple)
