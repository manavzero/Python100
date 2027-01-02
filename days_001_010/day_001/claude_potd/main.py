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

report = """========================================
OPERATION: """+operation_code+"""
========================================
BEFORE THE SWITCH\n"""+agent1_name+""" | Hideout: """+agent2_hideout+''' | Passphrase: "'''+agent2_passphrase+'''"\n'''+agent2_name+""" | Hideout: """+agent1_hideout+''' | Passphrase: "'''+agent1_passphrase+'''"\n----------------------------------------
AFTER THE SWITCH\n'''+agent1_name+""" | Hideout: """+agent1_hideout+''' | Passphrase: "'''+agent1_passphrase+'''"\n'''+agent2_name+""" | Hideout: """+agent2_hideout+''' | Passphrase: "'''+agent2_passphrase+'''"\n----------------------------------------
RADIO CHECK\n'''+agent1_name+''' says "'''+agent1_passphrase+'''" from '''+ agent1_hideout+""".\n"""+agent2_name+''' replies "'''+agent2_passphrase+'''" from '''+ agent2_hideout+"""."""
print(report)