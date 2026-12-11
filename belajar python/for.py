
# =================================
# BASIC RPG COMBAT SYSTEM
# =================================

# STATUS PLAYER
player_name = "Hunter"
player_hp = 100
player_damage = 25

# STATUS MONSTER
monster_name = "Goblin"
monster_hp = 60

print("===== RPG BATTLE SYSTEM =====")
print(f"Player: {player_name}")
print(f"HP Player: {player_hp}")
print(f"Monster: {monster_name}")
print(f"HP Monster: {monster_hp}")

# MULAI PERTARUNGAN
while player_hp > 0 and monster_hp > 0:

    print("\n===== MENU BATTLE =====")
    print("1. Attack")
    print("2. Check Status")

    choice = input("Pilih aksi: ")

    if choice == "1":

        monster_hp -= player_damage

        print(f"\n{player_name} menyerang!")
        print(f"Damage: {player_damage}")
        print(f"HP Monster tersisa: {max(0, monster_hp)}")

        if monster_hp <= 0:
            print("\nMONSTER DEFEATED!")
            break

        player_hp -= 15

        print(f"{monster_name} menyerang balik!")
        print(f"HP Player tersisa: {max(0, player_hp)}")

    elif choice == "2":

        print("\n===== STATUS =====")
        print(f"Player HP: {player_hp}")
        print(f"Monster HP: {monster_hp}")

    else:
        print("Pilihan tidak tersedia!")

# HASIL PERTARUNGAN
if player_hp <= 0:
    print("\nGAME OVER!")

elif monster_hp <= 0:
    print("\nVICTORY! YOU WIN!")
