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
        initial_class = "^xdg-desktop-portal-gtk$",
    },
    float = true,
    size = { 700, 650 },
    center = true,
})

hl.window_rule({
    name = "linuxpc-settings",
    match = {
        initial_class = "^org\\.linuxpc\\.Settings$",
    },
    float = true,
    monitor = "DP-2",
    center = true,
    focus_on_activate = true,
})

hl.layer_rule({
    name = "no-anim-selection",
    match = {
        namespace = "selection",
    },
    no_anim = true,
})
