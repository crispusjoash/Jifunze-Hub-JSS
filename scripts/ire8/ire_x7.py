"""Extra Grade 8 IRE content, strand 6 (Muamalat: divorce, trade and finance); wording is our own.  Same layout as ire_x1.py.
Corrections to the notes: talaq is pronounced once at a time in a period of purity (not three at once); khul' needs the husband's agreement or a court decision;
the Prophet (S.A.W.) did a mudarabah with Khadijah (R.A.)'s capital; the verse quoted for partnership in the notes is replaced by Al-Baqarah 2:275 on trade and riba."""
EXTRA = {
('6-1', 1): dict(
  beats=[("Muamalat means dealings between people. Marriage is a strong bond (mithaqun ghaliz, An-Nisa 4:21) based on love and mercy (Ar-Rum 30:21). Conflicts in marriage can come from poor communication, money problems, lack of respect for each other's rights, cruelty, unfaithfulness, interference by relatives and unfulfilled duties.",
          "Causes of conflict in marriage", ["poor communication", "money problems", "disrespect for rights, cruelty", "unfaithfulness, outside interference"])],
  quiz=[("m", "Marriage in the Qur'an is described as:", "a strong bond", ["a contract for money only", "a game", "a punishment"]),
        ("t", "Poor communication can cause conflict in marriage.", True)]),
('6-1', 2): dict(
  beats=[("Islam asks spouses to solve problems peacefully. First talk kindly and be patient, then advise, and then bring in elders. If the couple fear a breach, appoint one arbitrator from his family and one from hers, and Allah (S.W.T.) will bring reconciliation if they want it (An-Nisa 4:35).",
          "Resolving conflict (An-Nisa 4:35)", ["talk kindly and with patience", "ask for advice", "arbitrators from both families", "Allah brings reconciliation"]),
         ("Divorce is the last resort. The Prophet (S.A.W.) said that among the lawful things, divorce is the most disliked by Allah. Husband and wife should respect each other's rights, forgive, pray for one another and seek counselling before any separation.",
          "Divorce is a last resort", ["lawful but disliked", "reconcile first", "respect rights and forgive", "seek counsel and pray"])],
  revs=[('ol', 'How are marriage conflicts resolved in Islam?', ["Talk calmly and <b>patiently</b>.", "Remember the <b>rights and duties</b> of each spouse.", "Ask <b>elders</b> or a counsellor for advice.", "Appoint <b>arbitrators</b> from both families (4:35).", "Only then consider <b>divorce</b>, as a last resort."])],
  quiz=[("m", "The Qur'an advises appointing arbitrators from:", "both families", ["the army", "the market", "neighbouring towns"]),
        ("t", "Divorce is the first step to take in a disagreement.", False)]),
('6-2', 1): dict(
  beats=[("Talaq is divorce started by the husband. It is pronounced once, in a period when the wife is pure and no intimacy has taken place, and then the iddah (waiting period) begins. During iddah the husband may take her back, and he must support her and not drive her from the home (At-Talaq 65:1-2).",
          "Talaq: the steps", ["one pronouncement, in a pure period", "iddah (waiting period) begins", "he may take her back", "he must support her"]),
         ("Khul' is a divorce asked for by the wife. She asks the husband, usually returning the mahr or agreeing a payment, and he accepts. If they disagree, a court can decide. The Prophet (S.A.W.) allowed it in the case of Thabit's wife who disliked living with him (Bukhari).",
          "Khul' (divorce asked for by the wife)", ["wife asks to end the marriage", "returns the mahr or an agreed amount", "husband agrees, or the court decides", "hadith of the wife of Thabit"])],
  revs=[('tb', 'What are the types of divorce?', ['Type', 'Who starts it', 'Main point'],
         [['Talaq', 'The husband', 'One pronouncement, then iddah'], ['Khul’', 'The wife', 'She gives back the mahr or an agreed amount'], ['Faskh', 'The court', 'Marriage annulled for harm or neglect'], ['Tafwid', 'The wife, by delegation', 'Husband gave her the right to divorce']])],
  quiz=[("m", "The waiting period after divorce is called:", "iddah", ["mahr", "hijra", "sadaqah"]),
        ("m", "Divorce asked for by the wife is called:", "khul'", ["talaq", "zakat", "hajj"]),
        ("t", "During the iddah the husband must support his wife.", True)]),
('6-2', 2): dict(
  beats=[("Faskh is annulment by a judge when a marriage cannot continue because of abuse, neglect, failure to provide or serious harm. Tafwid is when the husband gives his wife the right to divorce herself under agreed conditions. Both protect people from being trapped in harm.",
          "Faskh and tafwid", ["faskh: judge ends the marriage", "reasons: abuse, neglect, no support", "tafwid: husband delegates the right", "protects from harm"])],
  quiz=[("t", "Faskh is a divorce decided by a judge.", True)]),
('6-2', 3): dict(
  beats=[("Effects of divorce can be painful: children suffer, families are upset, there may be money problems and loneliness. Islam asks for kindness: pay what is due (mahr and support), keep the children's welfare first, treat each other fairly and part “with kindness” (Al-Baqarah 2:229). We should not hurry to divorce.",
          "Effects of divorce", ["children and families are affected", "money problems and loneliness", "pay what is due, be fair", "part with kindness (2:229)"])],
  quiz=[("t", "Islam allows divorce but teaches that it should be a last resort.", True)]),
('6-3', 1): dict(
  beats=[("Islamic business is built on honesty and mutual consent. Allah (S.W.T.) has permitted trade and forbidden riba (Al-Baqarah 2:275). Traders must give full measure, avoid fraud, state faults in goods and agree terms clearly. “The honest, trustworthy merchant is with the prophets, the truthful and the martyrs” (Tirmidhi).",
          "Rules of trade", ["trade is lawful, riba is not", "give full measure", "no fraud or cheating", "the honest merchant is rewarded"]),
         ("Contracts should be clear and written when a debt has a fixed term (2:282). Avoid gharar, which is excessive uncertainty or selling what you do not have. Zakat, usually 2.5% of savings above nisab, helps the poor and balances wealth. Profit and risk are shared fairly.",
          "Clear contracts, gharar and zakat", ["write down debts (2:282)", "avoid gharar: uncertain deals", "zakat 2.5% to help the poor", "share profit and risk"])],
  revs=[('ul', 'What are the main rules of Islamic business?', ["<b>No riba</b> (interest or usury).", "<b>No gharar</b>: no excessive uncertainty or cheating.", "<b>Honesty</b> and full measure.", "<b>Mutual consent</b> of buyer and seller.", "<b>No haram goods</b>: alcohol, pork, drugs, gambling.", "Pay <b>zakat</b> and share profit and risk."])],
  quiz=[("m", "Interest on a loan is called:", "riba", ["zakat", "sadaqah", "waqf"]),
        ("m", "Selling something with great uncertainty is called:", "gharar", ["bai'", "ijarah", "salaf"]),
        ("t", "A buyer and seller must agree freely to a sale.", True)]),
('6-3', 2): dict(
  beats=[("Prohibited practices include riba, gharar, cheating with false weights, selling haram goods such as alcohol and drugs, hoarding to raise prices, bribery and gambling. They harm the poor, break trust and spoil the economy.",
          "Prohibited business practices", ["riba and gharar", "false weights and fraud", "haram goods", "hoarding, bribery, gambling"]),
         ("Islamic finance works without interest. Interest-free banks use profit-sharing and leasing. Sukuk are Islamic bonds that give a share of the profit of an asset. Takaful is cooperative insurance where members share risk and help each other.",
          "Islamic finance", ["interest-free banking", "sukuk: shares in real assets", "takaful: shared-risk insurance", "profit and loss sharing"])],
  quiz=[("m", "Takaful is:", "cooperative insurance", ["a type of prayer", "a kind of loan with interest", "a market"]),
        ("t", "Islamic banks avoid charging interest.", True)]),
('6-3', 3): dict(
  beats=[("Contracts in Islamic trade: Mudarabah is profit-sharing where one gives capital and the other gives work, and the capital owner bears any loss. Musharakah is a joint venture where all contribute capital and share profit and loss. Murabaha is cost-plus sale where the seller discloses the cost and the profit margin.",
          "Mudarabah, musharakah, murabaha", ["mudarabah: capital + work", "musharakah: joint venture", "murabaha: cost plus an agreed profit", "no interest in any of them"]),
         ("Ijarah is leasing, salaf is advance payment for goods delivered later, istisna' is a contract to make goods to order, wakalah is agency, and bai' is a simple sale. All need clear terms, agreement of both sides and honesty. The Prophet (S.A.W.) traded for Khadijah (R.A.) with her capital.",
          "Ijarah, salaf, istisna', wakalah, bai'", ["ijarah: lease", "salaf: advance payment", "istisna': made-to-order", "wakalah: agent; bai': sale"])],
  revs=[('tb', 'What are the contracts in Islamic trade?', ['Contract', 'Meaning', 'Example'],
         [['Mudarabah', 'Profit-sharing: capital and work', 'Investor funds a trader'], ['Musharakah', 'Joint venture', 'Two partners start a shop'], ['Murabaha', 'Cost-plus sale', 'Bank buys a car and sells at a stated profit'], ['Ijarah', 'Leasing', 'Renting a tractor'], ['Salaf', 'Advance payment', 'Paying now for next season’s maize'], ['Istisna’', 'Made to order', 'Ordering furniture'], ['Wakalah', 'Agency', 'An agent sells your goods'], ['Bai’', 'Sale', 'Buying a book']])],
  quiz=[("m", "A lease is called:", "ijarah", ["salaf", "wakalah", "bai'"]),
        ("m", "A contract to manufacture goods to order is:", "istisna'", ["ijarah", "murabaha", "bai'"]),
        ("t", "In mudarabah one partner gives the capital and the other gives the work.", True)]),
}
GLOSS = {
 '6-1': [("Muamalat", "Dealings and transactions between people."), ("Mithaq", "A strong covenant, as marriage is described in the Qur'an.")],
 '6-2': [("Talaq", "Divorce started by the husband."), ("Khul'", "Divorce asked for by the wife."), ("Faskh", "Annulment of a marriage by a judge."), ("Tafwid", "Delegating the right to divorce to the wife."), ("Iddah", "The waiting period after divorce or the death of a husband.")],
 '6-3': [("Riba", "Interest or usury."), ("Gharar", "Excessive uncertainty in a contract."), ("Mudarabah", "A profit-sharing partnership of capital and work."), ("Musharakah", "A joint venture sharing profit and loss."), ("Murabaha", "A cost-plus sale."), ("Ijarah", "A lease."), ("Takaful", "Cooperative Islamic insurance."), ("Sukuk", "Islamic bonds.")],
}
