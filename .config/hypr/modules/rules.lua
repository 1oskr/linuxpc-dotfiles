local function resolve_wordreference_class()
    local command = [[for desktop in "$HOME"/.local/share/applications/firefox.webapp-*.desktop; do [ -f "$desktop" ] || continue; name=$(sed -n 's/^Name=//p' "$desktop" | head -n 1); exec_line=$(sed -n 's/^Exec=//p' "$desktop" | head -n 1); if [ "$name" = "WordReference" ] && printf '%s' "$exec_line" | grep -q 'https://www[.]wordreference[.]com/'; then base=${desktop##*/}; base=${base%.desktop}; case "$base" in firefox.webapp-[0-9a-f-]*) printf '%s\n' "$base";; esac; fi; done]]
    local pipe = io.popen(command, "r")
    if not pipe then
        return nil
    end

    local matches = {}
    for line in pipe:lines() do
        table.insert(matches, line)
    end
    pipe:close()

    if #matches ~= 1 then
        return nil
    end
    return matches[1]
end

local wordreference_class = resolve_wordreference_class()

hl.window_rule({
    name = "ytm-opacity",
    match = {
        initial_class = "^YouTube Music Desktop App$",
    },
    opacity = "0.9 override 0.5 override",
})

hl.window_rule({
    match = {
        initial_class = "^com[.]microsoft[.]VSCode$",
    },
    workspace = "1",
})

hl.window_rule({
    match = {
        initial_class = "^Chatgpt$",
    },
    workspace = "2",
})

hl.window_rule({
    match = {
        initial_class = "^firefox$",
    },
    workspace = "3",
})

if wordreference_class then
    hl.window_rule({
        name = "wordreference-floating",
        match = {
            initial_class = "^" .. wordreference_class:gsub("%.", "[.]") .. "$",
        },
        float = true,
        size = { 804, 600 },
        center = true,
    })
end

hl.layer_rule({
    name = "no-anim-selection",
    match = {
        namespace = "selection",
    },
    no_anim = true,
})
