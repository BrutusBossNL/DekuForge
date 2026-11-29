#pragma once

enum { DF_OPT_CATCH_CHOICE = 721 };
enum DfCatchChoice { DF_CATCH_DEFAULT, DF_CATCH_BASS, DF_CATCH_LOACH, DF_CATCH_BIGGEST };

#ifdef DF_FISHING_HOST
enum {
    DF_LURE_ACTIVE = 0x20,
    DF_LURE_PHASE = 0x24,
    DF_LURE_REQUEST = 0x104,
    DF_LURE_FIGHTING = 5,
    DF_LURE_LAND = 6,
};

static int df_pond_fish(Ctx *c, uint64_t actor) {
    return df_actor_named(c, actor, "Animal_Fish_Bass") ||
           df_actor_named(c, actor, "Animal_Fish_Loach");
}

void df_guest_land_fish(Ctx *c) {
    int rx_option(int id, int otherwise);
    if (!(rx_option(DF_OPT_RESOURCE_MASK, 0) & (1 << DF_RESOURCE_FISH))) return;
    const uint64_t action = c->x[19];
    const uint64_t fish = df_pointer(c, action + 0x18);
    const uint64_t lure = df_pointer(c, action + 0x20);
    if (!lure || !hos_mem_region(lure, DF_LURE_REQUEST + 4) ||
        !(recomp_load8(c, lure + DF_LURE_ACTIVE) & 1) ||
        recomp_load32(c, lure + DF_LURE_PHASE) != DF_LURE_FIGHTING ||
        recomp_load32(c, lure + DF_LURE_REQUEST) != DF_LURE_FIGHTING ||
        !df_pond_fish(c, fish)) return;

    // Request the same transition as a successful reel-in. The lure then
    // runs its own catch sequence, including player cleanup and catch credit.
    recomp_store32(c, lure + DF_LURE_REQUEST, DF_LURE_LAND);
}

void df_guest_catch_species(Ctx *c) {
    int rx_option(int id, int otherwise);
    // The player action copies this lure species into its catch state, and
    // the catch event uses the same enum to set the pond's Loach flag.
    if (c->x[8] > 1) return;
    const int choice = rx_option(DF_OPT_CATCH_CHOICE, DF_CATCH_DEFAULT);
    if (choice == DF_CATCH_BASS || choice == DF_CATCH_LOACH)
        c->x[8] = choice == DF_CATCH_LOACH;
}

void df_guest_catch_size(Ctx *c) {
    int rx_option(int id, int otherwise);
    if (rx_option(DF_OPT_CATCH_CHOICE, DF_CATCH_DEFAULT) != DF_CATCH_BIGGEST) return;
    const uint64_t size = (uint32_t)c->x[0];
    // Both callers keep the resolved fish handle at FP+0x18. The hook
    // runs after the size getter restores that frame pointer.
    const uint64_t handle = df_pointer(c, c->x[29] + 0x18);
    const uint64_t fish = handle ? df_pointer(c, handle + 0x18) : 0;
    if (!size || size > 999 || !df_pond_fish(c, fish)) return;
    const uint64_t components = df_pointer(c, fish + 0x270);
    const uint64_t fish_parameters = components ? df_pointer(c, components + 0x218) : 0;
    const uint64_t config = fish_parameters ? df_pointer(c, fish_parameters + 0x20) : 0;
    if (!config || !hos_mem_region(config, 0x297)) return;

    // Use the game's maximum-size getter so inherited fish parameters apply.
    const uint64_t entry = df_call_guest(c, 0x82d65530ULL, &config, 1);
    if (!hos_mem_region(entry, 4)) return;
    const uint32_t maximum = recomp_load32(c, entry);
    if (maximum >= size && maximum <= 999) c->x[0] = maximum;
}
#endif
