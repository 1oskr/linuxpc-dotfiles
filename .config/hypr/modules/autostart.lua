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

hl.on("hyprland.start", function()
    os.execute("cliphist wipe")
    hl.exec_cmd("systemctl --user start hyprland-session.target")

	hl.exec_cmd("lxpolkit")
	hl.exec_cmd("hyprsunset")
	hl.exec_cmd("hypridle")
	hl.exec_cmd("hyprpaper")
	if wordreference_class then
		hl.exec_cmd("gtk-launch " .. wordreference_class)
	end
	hl.exec_cmd("wl-paste --type text --watch ~/.local/bin/cliphist-store-meta text")
	hl.exec_cmd("wl-paste --type image --watch ~/.local/bin/cliphist-store-meta image")
end)

hl.on("hyprland.shutdown", function()
    os.execute("cliphist wipe")
    os.execute("systemctl --user stop hyprland-session.target && sleep 0.1")
end)
