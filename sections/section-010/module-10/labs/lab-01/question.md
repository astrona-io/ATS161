# Write A Station File From A Description

The folder `~/fleet-161-010-01-01` holds `outpost.yaml`, the settings of the outpost station. The bridge station needs a settings file in the same shape.

Create `bridge.yaml` in the same folder with this data:

1. The station is `bridge` and the region is `south`.
2. `dock` is a mapping with `bays` set to the number 3 and `shielded` set to the boolean true.
3. `crew` is a list of two crew members, in this order:
   - Nova Reyes, role `pilot`, shifts `early` and `late`;
   - Kai Okafor, role `engineer`, shift `night`.

Each crew member is a mapping with exactly the keys `name`, `role` and `shifts`, and `shifts` is always a list, even with one item. The top level has exactly the keys `station`, `region`, `dock` and `crew`.

You are done when `astrona submit --watch` shows every check passing. Do not change `outpost.yaml`.
