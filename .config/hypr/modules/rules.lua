hl.window_rule({
    name = "ytm-opacity",
    match = {
        initial_class = "^YouTube Music Desktop App$",
    },
    opacity = "0.9 override 0.5 override",
})

hl.layer_rule({
    name = "no-anim-selection",
    match = {
        namespace = "selection",
    },
    no_anim = true,
})
