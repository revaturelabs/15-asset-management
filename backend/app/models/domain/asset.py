ASSET_STATUSES = ["available", "assigned", "in_repair", "retired", "lost"]

ASSET_CATEGORIES = ["laptop", "monitor", "keyboard", "mouse", "phone", "tablet", "printer", "other"]

ASSET_LOCATIONS = ["office_floor_1", "office_floor_2", "warehouse", "remote"]

VALID_STATUS_TRANSITIONS = {
    "available": ["assigned", "in_repair", "retired", "lost"],
    "assigned": ["available", "in_repair", "retired", "lost"],
    "in_repair": ["available", "retired", "lost"],
    "retired": [],
    "lost": ["available"],
}
