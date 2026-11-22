local profiles = {
    ["100"] = { scale = 1, dp2 = "1080x400", dp1 = "3000x500" },
    ["125"] = { scale = 1.25, dp2 = "864x320", dp1 = "2400x400" },
    ["133"] = { scale = 4/3, dp2 = "810x300", dp1 = "2250x375" },
    ["150"] = { scale = 1.5, dp2 = "720x267", dp1 = "2000x333" },
}

local state_root = os.getenv("XDG_STATE_HOME")
local home = os.getenv("HOME")
local profile_name = "133"

if state_root == "" then
    state_root = nil
end

if state_root or home then
    local state_file = io.open((state_root or (home .. "/.local/state")) .. "/linuxpc/monitor-scale", "r")
    if state_file then
        local saved = state_file:read("*a")
        state_file:close()
        saved = saved and saved:match("^(%d+)%s*$")
        if profiles[saved] then
            profile_name = saved
        end
    end
end

local profile = profiles[profile_name]

hl.monitor({
    output = "DP-1",
    mode = "1920x1080@143.98",
    position = profile.dp1,
    scale = profile.scale,
})

hl.monitor({
    output = "DP-2",
    mode = "1920x1080@180",
    position = profile.dp2,
    scale = profile.scale,
})

hl.monitor({
    output = "HDMI-A-1",
    mode = "1920x1080@60",
    position = "0x0",
    scale = profile.scale,
    transform = 1,
})
