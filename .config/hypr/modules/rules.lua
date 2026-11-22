hl.window_rule({
    name = "ytm-opacity",
    match = {
        initial_class = "^YouTube Music Desktop App$",
    },
    opacity = "0.9 override 0.5 override",
})

hl.window_rule({
    name = "xdg-desktop-portal-gtk-filechooser",
    match = {
        initial_class = "^Xdg-desktop-portal-gtk$",
    },
    float = true,
    size = { 900, 1000 },
    center = true,
})

hl.layer_rule({
    name = "no-anim-selection",
    match = {
        namespace = "selection",
    },
    no_anim = true,
})
