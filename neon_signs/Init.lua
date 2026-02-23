-- Neon Signs Mod para Luanti
-- Carteles de neón personalizables con múltiples colores

-- Configuración del mod
local neon_signs = {}
neon_signs.light_level = tonumber(minetest.settings:get("neon_signs_light_level")) or 12
neon_signs.max_chars = tonumber(minetest.settings:get("neon_signs_max_chars")) or 20
neon_signs.max_lines = tonumber(minetest.settings:get("neon_signs_max_lines")) or 5

-- Definición de colores disponibles
neon_signs.colors = {
    {name = "blue", description = "Azul", hex = "#00BFFF", dye = "blue"},
    {name = "yellow", description = "Amarillo", hex = "#FFFF00", dye = "yellow"},
    {name = "red", description = "Rojo", hex = "#FF0000", dye = "red"},
    {name = "orange", description = "Naranja", hex = "#FF8C00", dye = "orange"},
    {name = "brown", description = "Marrón", hex = "#8B4513", dye = "brown"},
    {name = "pink", description = "Rosa", hex = "#FFB6C1", dye = "pink"},
    {name = "magenta", description = "Fucsia", hex = "#FF00FF", dye = "magenta"},
    {name = "violet", description = "Violeta", hex = "#8B00FF", dye = "violet"},
    {name = "green", description = "Verde", hex = "#00FF00", dye = "green"},
    {name = "grey", description = "Gris", hex = "#808080", dye = "grey"},
    {name = "white", description = "Blanco", hex = "#FFFFFF", dye = "white"},
    {name = "black", description = "Negro", hex = "#000000", dye = "black"},
    {name = "cyan", description = "Celeste", hex = "#00FFFF", dye = "cyan"},
}

-- Función para obtener la metadata del texto del cartel
local function get_sign_text(pos)
    local meta = minetest.get_meta(pos)
    return meta:get_string("text") or ""
end

-- Función para establecer el texto del cartel
local function set_sign_text(pos, text)
    local meta = minetest.get_meta(pos)
    meta:set_string("text", text)
    update_sign_entity(pos)
end

-- Función para mostrar el formspec del editor
local function show_sign_editor(pos, player)
    local meta = minetest.get_meta(pos)
    local text = meta:get_string("text") or ""
    local player_name = player:get_player_name()
    
    local formspec = "size[8,6]" ..
        "label[0.5,0.3;Editor de Cartel de Neón]" ..
        "textarea[0.5,1;7.5,4;sign_text;Texto del cartel (máx. " .. 
        neon_signs.max_lines .. " líneas, " .. neon_signs.max_chars .. " caracteres/línea);" .. 
        minetest.formspec_escape(text) .. "]" ..
        "button_exit[2.5,5;3,1;save;Guardar]"
    
    minetest.show_formspec(player_name, "neon_signs:editor_" .. minetest.pos_to_string(pos), formspec)
end

-- Manejador de formspec
minetest.register_on_player_receive_fields(function(player, formname, fields)
    if not formname:match("^neon_signs:editor_") then
        return
    end
    
    if fields.save and fields.sign_text then
        local pos_string = formname:sub(21)
        local pos = minetest.string_to_pos(pos_string)
        
        if not pos then
            return
        end
        
        local player_name = player:get_player_name()
        if minetest.is_protected(pos, player_name) then
            minetest.chat_send_player(player_name, "No tienes permiso para editar este cartel.")
            return
        end
        
        local lines = {}
        for line in fields.sign_text:gmatch("[^\r\n]+") do
            if #lines < neon_signs.max_lines then
                local trimmed = line:sub(1, neon_signs.max_chars)
                table.insert(lines, trimmed)
            end
        end
        
        local final_text = table.concat(lines, "\n")
        set_sign_text(pos, final_text)
        
        minetest.chat_send_player(player_name, "¡Cartel de neón actualizado!")
    end
end)

function update_sign_entity(pos)
    local meta = minetest.get_meta(pos)
    local text = meta:get_string("text")
    if text and text ~= "" then
        meta:set_string("infotext", "Cartel de Neón\n" .. text)
    else
        meta:set_string("infotext", "Cartel de Neón (vacío)\nClic derecho para editar")
    end
end

for _, color in ipairs(neon_signs.colors) do
    local nodename = "neon_signs:sign_" .. color.name
    
    minetest.register_node(nodename, {
        description = "Cartel de Neón " .. color.description,
        drawtype = "nodebox",
        tiles = {
            "neon_sign_" .. color.name .. "_top.png",
            "neon_sign_" .. color.name .. "_bottom.png",
            "neon_sign_" .. color.name .. "_side.png",
            "neon_sign_" .. color.name .. "_side.png",
            "neon_sign_" .. color.name .. "_back.png",
            "neon_sign_" .. color.name .. "_front.png",
        },
        inventory_image = "neon_sign_" .. color.name .. "_inv.png",
        paramtype = "light",
        paramtype2 = "facedir",
        sunlight_propagates = true,
        light_source = neon_signs.light_level,
        node_box = {
            type = "fixed",
            fixed = {-0.5, -0.5, 0.4, 0.5, 0.5, 0.5}
        },
        groups = {cracky = 2, oddly_breakable_by_hand = 2},
        sounds = default.node_sound_glass_defaults(),
        
        on_construct = function(pos)
            local meta = minetest.get_meta(pos)
            meta:set_string("text", "")
            meta:set_string("infotext", "Cartel de Neón " .. color.description .. "\nClic derecho para editar")
        end,
        
        on_rightclick = function(pos, node, player, itemstack, pointed_thing)
            show_sign_editor(pos, player)
        end,
        
        on_punch = function(pos, node, player, pointed_thing)
            local text = get_sign_text(pos)
            if text and text ~= "" then
                minetest.chat_send_player(player:get_player_name(), "Texto del cartel: " .. text)
            end
        end,
        
        after_place_node = function(pos, placer, itemstack, pointed_thing)
            update_sign_entity(pos)
        end,
        
        on_destruct = function(pos)
        end,
    })
    
    if minetest.get_modpath("default") and minetest.get_modpath("dye") then
        minetest.register_craft({
            output = nodename,
            recipe = {
                {"default:glass", "dye:" .. color.dye, "default:glass"},
                {"default:glass", "default:torch", "default:glass"},
                {"default:glass", "default:glass", "default:glass"},
            }
        })
    end
end

for _, color in ipairs(neon_signs.colors) do
    local nodename = "neon_signs:frame_" .. color.name
    
    minetest.register_node(nodename, {
        description = "Marco de Neón " .. color.description,
        drawtype = "nodebox",
        tiles = {
            "neon_frame_" .. color.name .. "_edge.png",
            "neon_frame_" .. color.name .. "_edge.png",
            "neon_frame_" .. color.name .. "_edge.png",
            "neon_frame_" .. color.name .. "_edge.png",
            "neon_frame_" .. color.name .. "_back.png",
            "neon_frame_" .. color.name .. "_front.png",
        },
        inventory_image = "neon_frame_" .. color.name .. "_inv.png",
        paramtype = "light",
        paramtype2 = "facedir",
        sunlight_propagates = true,
        light_source = neon_signs.light_level,
        node_box = {
            type = "fixed",
            fixed = {
                {-0.5, -0.5, 0.4, 0.5, -0.4, 0.5},
                {-0.5, 0.4, 0.4, 0.5, 0.5, 0.5},
                {-0.5, -0.5, 0.4, -0.4, 0.5, 0.5},
                {0.4, -0.5, 0.4, 0.5, 0.5, 0.5},
            }
        },
        groups = {cracky = 2, oddly_breakable_by_hand = 2},
        sounds = default.node_sound_glass_defaults(),
    })
    
    if minetest.get_modpath("default") and minetest.get_modpath("dye") then
        minetest.register_craft({
            output = nodename,
            recipe = {
                {"default:glass", "dye:" .. color.dye, "default:glass"},
                {"dye:" .. color.dye, "", "dye:" .. color.dye},
                {"default:glass", "default:torch", "default:glass"},
            }
        })
    end
end

minetest.register_chatcommand("neon_info", {
    params = "",
    description = "Información sobre el mod de carteles de neón",
    privs = {server = true},
    func = function(name, param)
        return true, "Neon Signs Mod v1.0\n" ..
            "Colores disponibles: " .. #neon_signs.colors .. "\n" ..
            "Nivel de luz: " .. neon_signs.light_level .. "\n" ..
            "Máx. caracteres/línea: " .. neon_signs.max_chars .. "\n" ..
            "Máx. líneas: " .. neon_signs.max_lines
    end,
})

minetest.log("action", "[Neon Signs] Mod cargado exitosamente con " .. #neon_signs.colors .. " colores disponibles.")

print("=================================")
print("Neon Signs Mod v1.0 - Cargado")
print("Carteles de neón con " .. #neon_signs.colors .. " colores")
print("=================================")