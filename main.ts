player.onChat("night", function () {
    mobs.applyEffect(NIGHT_VISION, mobs.target(NEAREST_PLAYER), 10, 1)
    gameplay.timeSet(gameplay.time(MIDNIGHT))
})
player.onChat("fly", function () {
    mobs.applyEffect(LEVITATION, mobs.target(LOCAL_PLAYER), 10, 1)
})
player.onChat("run", function () {
    mobs.applyEffect(FIRE_RESISTANCE, mobs.target(NEAREST_PLAYER), 10, 1)
    blocks.fill(
    FIRE,
    pos(-5, 0, -5),
    pos(5, 0, 5),
    FillOperation.Replace
    )
})
player.onItemInteracted(APPLE, function () {
    mobs.applyEffect(SPEED, mobs.target(NEAREST_PLAYER), 10, 1)
})
