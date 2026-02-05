import sc2
from sc2.ids.unit_typeid import UnitTypeId
from sc2.ids.ability_id import AbilityId

class StrategicProtossBot(sc2.BotAI):
    """
    Demonstration of high-level AI concepts in StarCraft II.
    Focuses on 'Doom Push' logic and 'Deathball' management.
    """
    
    async def on_step(self, iteration):
        if iteration == 0:
            await self.chat_send("Strategic AI Initialized.")

        await self.manage_macro()
        await self.manage_combat()

    async def manage_macro(self):
        # Automate Warp Gate production and Chrono Boost logic
        if self.townhalls.ready:
            nexus = self.townhalls.ready.random
            if not nexus.is_idle and not nexus.has_buff(sc2.ids.buff_id.BuffId.CHRONOBOOSTENERGYCOST):
                if nexus.energy >= 50:
                    nexus(AbilityId.EFFECT_CHRONOBOOSTENERGYCOST, nexus)

    async def manage_combat(self):
        """
        Implements the 'Doom Push' strategy.
        Waits for max supply or critical army mass before engaging.
        """
        army = self.units.not_structure.exclude_type(UnitTypeId.PROBE)
        
        # Attack trigger: Critical mass reached (200 supply or near it)
        if self.supply_used >= 190 and self.supply_army > 80:
            target = self.enemy_start_locations[0]
            for unit in army:
                unit.attack(target)
                
        # Defensive Stance: Stay at home and cluster together (Deathball logic)
        else:
            for unit in army:
                if unit.type_id == UnitTypeId.OBSERVER:
                    # Maintain detection over the main army
                    if army.not_type(UnitTypeId.OBSERVER).exists:
                        closest_combat_unit = army.not_type(UnitTypeId.OBSERVER).closest_to(unit)
                        unit.move(closest_combat_unit)
                else:
                    # Hold defensive position near expansion
                    unit.hold_position()

    def determine_unit_priority(self):
        """Dynamic ant-air prioritization logic."""
        if self.enemy_units.flying.exists:
            return UnitTypeId.STALKER
        return UnitTypeId.ZEALOT
