operation_code = input("enter operation code: ")
agent1_name = input("\nenter agent 1's name: ")
agent1_hideout = input("enter "+agent1_name+"'s hideout: ")
agent1_passphrase = input("enter "+agent1_name+"'s passphrase: ")
agent2_name = input("\nenter agent 2's name: ")
agent2_hideout = input("enter "+agent2_name+"'s hideout: ")
agent2_passphrase = input("enter "+agent2_name+"'s passphrase: ")

temp_hideout = agent1_hideout
agent1_hideout = agent2_hideout
agent2_hideout = temp_hideout

temp_passphrase = agent1_passphrase
agent1_passphrase = agent2_passphrase
agent2_passphrase = temp_passphrase

double_line = "========================================\n"
single_line = "----------------------------------------\n"
report = double_line + "OPERATION: " + operation_code + "\n" + double_line
report = report + "BEFORE THE SWITCH\n"
report = report + agent1_name + " | Hideout: " + agent2_hideout + ' | Passphrase: "' + agent2_passphrase + '"\n'
report = report + agent2_name + " | Hideout: " + agent1_hideout + ' | Passphrase: "' + agent1_passphrase + '"\n'
report = report + single_line + "AFTER THE SWITCH\n"
report = report + agent1_name + " | Hideout: " + agent1_hideout + ' | Passphrase: "' + agent1_passphrase + '"\n'
report = report + agent2_name + " | Hideout: " + agent2_hideout + ' | Passphrase: "' + agent2_passphrase + '"\n'
report = report + single_line + "RADIO CHECK\n"
report = report + agent1_name + ' says "' + agent1_passphrase + '" from ' + agent1_hideout + ".\n"
report = report + agent2_name + ' replies "' + agent2_passphrase + '" from ' + agent2_hideout + "."
print(report)