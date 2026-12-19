"""V4 asset upgrade: fetch CC0 Poly Haven textures (2k: Diffuse/nor_gl/Rough/AO -> tex/ph), HDRIs (2k .hdr -> tex/hdri)
and models (2k .blend + their textures -> assets/ph/<id>/). Skips what is already on disk. Usage: python fetch_assets.py (V1.6: into templates/film_engine/assets)"""
import json, sys, time, urllib.request
from pathlib import Path
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE)); import paths as _PA   # V1.6 engine
TEX = _PA.ASSETS / 'tex_ph'; HDRI = _PA.ASSETS / 'hdri'; MOD = _PA.ASSETS / 'ph_models'
UA = {'User-Agent': 'rc-asset-fetch/1.0'}
TEXTURES = ['long_white_tiles', 'square_tiled_wall', 'blue_floor_tiles_01', 'dirty_tiles', 'interior_tiles', 'painted_metal_shutter', 'blue_metal_plate',
            'metal_plate', 'metal_plate_02', 'rusty_metal_02', 'green_metal_rust', 'worn_tile_floor', 'old_linoleum_flooring_01', 'garage_floor',
            'painted_plaster_wall', 'white_plaster_02', 'concrete_wall_008', 'fabric_pattern_07', 'denim_fabric', 'dirty_carpet', 'worn_asphalt',
            'asphalt_02', 'concrete_pavement', 'dirt_floor', 'excavated_soil_wall', 'rock_wall_08', 'marble_tiles', 'terrazzo_tiles', 'granite_tile',
            'rusty_metal_grid', 'metal_grate_rusty', 'worn_plaster_wall', 'peeling_painted_wall', 'concrete_floor_worn_001', 'rubber_tiles',
            'plastered_wall_04', 'dirty_concrete', 'smooth_concrete_floor', 'square_tiles', 'rough_block_wall', 'brushed_concrete',
            'brick_wall_10', 'brown_mud_rocks_01', 'chipped_concrete', 'concrete_block_wall', 'concrete_debris', 'concrete_floor_painted',   # V1.6: every scan on disk
            'leafy_grass', 'sparse_grass', 'forrest_ground_01', 'grass_path_2', 'bark_brown_02', 'aerial_grass_rock']   # V1.6 showcase: fields and trees (sets_field.py)
HDRIS = ['bank_vault', 'abandoned_tiled_room', 'boiler_room', 'childrens_hospital', 'abandoned_hall_01', 'kloofendal_48d_partly_cloudy_puresky',
         'potsdamer_platz', 'urban_street_01', 'moonless_golf', 'satara_night']
MODELS = ['caged_hanging_light', 'industrial_caged_sconce', 'mounted_fluorescent_lights', 'metal_stool_01', 'metal_stool_02', 'old_bed_frame',
          'steel_frame_shelves_01', 'steel_frame_shelves_03', 'plastic_crate_01', 'cardboard_box_01', 'trashbag', 'wall_clock', 'security_camera_01',
          'security_camera_02', 'fire_alarm', 'metal_trash_can', 'plastic_broom', 'dustpan', 'WetFloorSign_01', 'sledgehammer_01', 'rusted_spade_01',
          'picke_dirty_01', 'cement_bag', 'street_lamp_01', 'street_lamp_02', 'fire_hydrant', 'utility_box_01', 'modular_chainlink_fence',
          'concrete_road_barrier', 'water_manhole_cover', 'metal_office_desk', 'television_02', 'Television_01', 'ceiling_fan', 'lightbulb_01',
          'pull_chain_light_socket', 'worn_metal_rack', 'tool_cart', 'CashRegister_01', 'Megaphone_01', 'flood_lights', 'security_light',
          'large_iron_gate', 'metal_toolbox', 'clipboard', 'binder_notebook', 'office_notepads', 'plastic_container', 'long_life_food',
          'russian_food_cans_01', 'medical_box', 'old_military_crate', 'hand_truck', 'crowbar_01', 'flathead_screwdriver', 'metal_jerrycan',
          'industrial_wall_lamp', 'hanging_industrial_lamp', 'modular_airduct_rectangular_01', 'modular_industrial_pipes_01', 'exterior_aircon_unit',
          'covered_car', 'concrete_road_barrier_02', 'modular_electric_cables', 'utility_box_02', 'plastic_monobloc_chair_01', 'SchoolChair_01',
          # V1.6 showcase (2026-12-12, approved download): fields, trees, the axe, the pistol (sets_field.py, ASSETS.md)
          'grass_medium_01', 'grass_medium_02', 'grass_bermuda_01', 'island_tree_01', 'island_tree_02', 'tree_small_02', 'tree_stump_01',
          'tree_stump_02', 'wooden_axe', 'wooden_axe_03', 'service_pistol', 'wooden_crate_01', 'wooden_crate_02', 'rock_07', 'stone_01',
          'boulder_01', 'dandelion_01', 'celandine_01', 'shrub_01', 'shrub_02', 'shrub_04', 'fern_02', 'dry_branches_medium_01', 'weed_plant_02']
# V1.6 showcase, the cabin (2026-12-12, the director: "more cozy like a cabin ... details and assets and light"): furniture and
# lamps at 2k, small things at 1k (light on RAM: a room shot loads every texture its pieces use). python fetch_assets.py cabin
CABIN_TEX = ['wood_trunk_wall', 'old_wooden_floor_02', 'roof_planks', 'rough_wood', 'stacked_stone_wall', 'floral_jacquard']
CABIN_2K = ['scandinavian_masonry_heater', 'Rockingchair_01', 'ArmChair_01', 'Sofa_01', 'GothicBed_01', 'WoodenTable_01', 'WoodenChair_01',
            'wooden_bookshelf_worn', 'Shelf_01', 'drawer_cabinet', 'ClassicNightstand_01', 'CoffeeTable_01', 'vintage_grandfather_clock_01',
            'lantern_chandelier_01', 'wooden_stool_01', 'painted_wooden_bench']
CABIN_1K = ['vintage_oil_lamp', 'Lantern_01', 'wooden_lantern_01', 'wooden_candlestick', 'book_encyclopedia_set_01', 'throw_pillows_01',
            'wicker_basket_01', 'wicker_basket_02', 'potted_plant_04', 'hanging_picture_frame_01', 'hanging_picture_frame_02',
            'fancy_picture_frame_01', 'mantel_clock_01', 'jug_01', 'pot_enamel_01', 'brass_pot_01', 'brass_pan_01', 'wooden_bowl_01',
            'wooden_cutting_board', 'tea_set_01', 'food_apple_01', 'wooden_bucket_01', 'hatchet', 'vintage_suitcase',
            'Ukulele_01', 'dartboard', 'ceramic_vase_01']
RES = {aid: '1k' for aid in CABIN_1K}
if len(sys.argv) > 1 and sys.argv[1] == 'cabin':
    TEXTURES, HDRIS, MODELS = CABIN_TEX, [], CABIN_2K + CABIN_1K
KINDS = {'Diffuse': 'Diffuse', 'nor_gl': 'nor_gl', 'Rough': 'Rough', 'AO': 'AO'}

def get(url, dst):
    if dst.exists() and dst.stat().st_size > 0: return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r: data = r.read()
            dst.write_bytes(data); return True
        except Exception as e:
            print('retry', url, e); time.sleep(2)
    print('FAILED', url); return False

def files(aid):
    with urllib.request.urlopen(urllib.request.Request(f'https://api.polyhaven.com/files/{aid}', headers=UA), timeout=60) as r: return json.loads(r.read())

n = 0
for aid in TEXTURES:
    try: F = files(aid)
    except Exception as e: print('skip', aid, e); continue
    for k, nm in KINDS.items():
        e = F.get(k, {}).get('2k', {}).get('jpg')
        if e: n += get(e['url'], TEX / f'{aid}_{nm}.jpg')
    print('tex', aid, flush=True)
for aid in HDRIS:
    try: F = files(aid)
    except Exception as e: print('skip', aid, e); continue
    e = F.get('hdri', {}).get('2k', {}).get('hdr')
    if e: n += get(e['url'], HDRI / f'{aid}_2k.hdr')
    print('hdri', aid, flush=True)
for aid in MODELS:
    try: F = files(aid)
    except Exception as e: print('skip', aid, e); continue
    r0 = RES.get(aid, '2k')
    b = F.get('blend', {}).get(r0, {}).get('blend') or F.get('blend', {}).get('2k', {}).get('blend') or F.get('blend', {}).get('1k', {}).get('blend')
    if not b: print('noblend', aid); continue
    n += get(b['url'], MOD / aid / f'{aid}.blend')
    for rel, inc in (b.get('include') or {}).items(): n += get(inc['url'], MOD / aid / rel)
    print('model', aid, flush=True)
print('DONE new files', n)
