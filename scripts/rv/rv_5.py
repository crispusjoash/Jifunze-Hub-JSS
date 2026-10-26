"""Strand 5 revision notes: 5.1 Financial services, 5.2 Government and business, 5.3 Business plan"""

def build(h):
    Q, P, UL, OL, TB, BOX, FIG, LAB, GAL, DIA = (h[k] for k in ('Q', 'P', 'UL', 'OL', 'TB', 'BOX', 'FIG', 'LAB', 'GAL', 'DIA'))
    R = {}

    # ===================================================== 5.1 FINANCIAL SERVICES
    R['5-1', 't1'] = [
        Q('What are financial institutions?',
          UL('Organisations that <b>keep, lend and move money</b> or protect against loss.', 'They help people and businesses to <b>save, borrow and invest</b>.', 'In Kenya the <b>Central Bank of Kenya</b> supervises banks, and other regulators supervise insurance and SACCOs.', 'Using a <b>licensed</b> institution keeps your money safe.')),
        Q('Which financial institutions are available in Kenya?',
          DIA('hub', 'Financial institutions in Kenya', centre='The entrepreneur', items=['Banks: KCB, Equity, Co-operative Bank', 'Insurance companies: protect against loss', 'SACCOs: member-owned savings and loans', 'Microfinance institutions: small loans', 'Mobile money services such as M-Pesa'], col='b'),
          TB(['Institution', 'What it is', 'Examples'],
             ['<b>Banks</b>', 'Keep savings, give loans, and let you pay and send money', 'KCB, Equity, Co-operative Bank'],
             ['<b>Insurance companies</b>', 'Protect against loss of property, health or life', 'Companies that provide cover'],
             ['<b>SACCOs</b>', 'Member-owned societies for savings and loans', 'Teachers, farmers and workers SACCOs'],
             ['<b>Microfinance institutions</b>', 'Small loans for small businesses', 'Microfinance banks'],
             ['<b>Mobile money</b>', 'Move and store money on a phone', 'M-Pesa'])),
    ]
    R['5-1', 't2'] = [
        Q('How are financial institutions classified?',
          DIA('tree', 'Ways of grouping financial institutions', root='Financial institutions in Kenya', groups=[
              {'h': 'Banking', 'items': ['Commercial banks', 'Microfinance banks'], 'col': 'b'},
              {'h': 'Insurance', 'items': ['Companies that provide cover'], 'col': 'g'},
              {'h': 'Co-operative', 'items': ['SACCOs owned by their members'], 'col': 'a'},
              {'h': 'Microfinance', 'items': ['Small loans and savings'], 'col': 'p'}]),
          TB(['', 'Formal', 'Informal'],
             ['<b>Meaning</b>', 'Licensed and regulated', 'Not licensed or regulated'],
             ['<b>Examples</b>', 'Banks, insurance companies, SACCOs, microfinance institutions', 'Chamas: small groups of friends or neighbours who save together'])),
        Q('Who owns financial institutions?',
          TB(['Institution', 'Owned by'],
             ['<b>Banks and insurers</b>', 'Shareholders or the government'],
             ['<b>SACCOs</b>', 'Their members, who also use the services'],
             ['<b>Chamas</b>', 'The members of the group']),
          BOX('Always check that the institution is <b>licensed</b>.')),
    ]
    R['5-1', 't3'] = [
        Q('What services are offered by different financial institutions in Kenya?',
          TB(['Institution', 'Services'],
             ['<b>Banks</b>', 'Savings accounts (may earn interest), loans and overdrafts, money transfer and payments (including mobile and internet banking), foreign exchange, safe keeping of valuables, advice to businesses'],
             ['<b>Insurance companies</b>', 'Cover for fire, theft, accident, health and life; you pay a premium'],
             ['<b>SACCOs</b>', 'Savings, affordable loans and dividends for members'],
             ['<b>Microfinance institutions</b>', 'Small loans, savings and business training'],
             ['<b>Mobile money</b>', 'Send, receive and store money, pay bills and buy airtime']),
          BOX('Entrepreneurs use these services to <b>save, borrow, protect and grow</b> their businesses.'), kiq=True),
        Q('How did a salon owner use financial services? (Mama Ciku)',
          TB(['Need', 'Service used'],
             ['Keep daily takings safe', 'A bank account'],
             ['Buy a hair dryer and chairs', 'A microfinance loan'],
             ['Protect the salon against fire', 'Insurance: a small premium'],
             ['Save for a bigger shop', 'A SACCO'],
             ['Receive payments from customers', 'Mobile money'])),
    ]
    R['5-1', 't4'] = [
        Q('How can an entrepreneur use financial services wisely?',
          DIA('cycle', 'Money habits of a successful entrepreneur', centre='Money habits', nodes=['Save regularly from profits', 'Borrow only what the business can repay', 'Insure stock and equipment', 'Keep records of money in and out', 'Repay on time'], col='g')),
        Q('How do you stay safe when using financial services?',
          UL('Use <b>licensed</b> institutions only.', 'Never share your <b>PIN or password</b>.', 'Beware of <b>fraud</b> and "get rich quick" offers.', '<b>Read and understand</b> the terms before signing.', 'Ask a <b>resource person</b> such as a bank officer or SACCO manager if you are unsure.')),
    ]

    # ===================================================== 5.2 GOVERNMENT AND BUSINESS
    R['5-2', 't1'] = [
        Q('Why is it important for the Government to get involved in business?',
          DIA('hub', 'Reasons for government involvement in business', centre='Government and business', items=['Protect consumers from unsafe or fake goods and unfair prices', 'Collect revenue (taxes) for schools, roads and hospitals', 'Keep competition fair so small businesses are not crushed', 'Create jobs and support entrepreneurs with loans and training', 'Protect the environment and workers', 'Promote fairness and equity across society'], col='b'),
          BOX('When businesses comply, everyone benefits.'), kiq=True),
        Q('What would happen if there were no rules?',
          UL('Sellers could sell <b>unsafe or fake goods</b>.', 'Powerful businesses could <b>push out small ones</b>.', 'Workers could be <b>underpaid or put in danger</b>.', 'Factories could <b>pollute</b> rivers and air.', 'The country could not afford <b>public services</b>.')),
    ]
    R['5-2', 't2'] = [
        Q('In what ways is the Government involved in business?',
          TB(['Way', 'What it means'],
             ['<b>Licensing and registration</b>', 'Businesses must be registered and licensed'],
             ['<b>Taxation</b>', 'Taxes on incomes, sales and imports'],
             ['<b>Regulation and standards</b>', 'KEBS sets and checks quality'],
             ['<b>Infrastructure and services</b>', 'Roads, power, water and security'],
             ['<b>Support</b>', 'Loans, grants, training and markets for entrepreneurs'],
             ['<b>Laws and policies</b>', 'Protect workers, buyers and the environment'],
             ['<b>Owning enterprises</b>', 'Some public utilities are owned by the government'])),
        Q('Which government bodies are involved in business in Kenya?',
          TB(['Body', 'Role'],
             ['<b>Business Registration Service</b>', 'Registers businesses'],
             ['<b>County governments</b>', 'Give trading licences'],
             ['<b>KRA</b> (Kenya Revenue Authority)', 'Collects national taxes'],
             ['<b>KEBS</b>', 'Gives standardisation marks for quality'],
             ['<b>Youth and women enterprise funds</b>', 'Support small businesses'])),
    ]
    R['5-2', 't3'] = [
        Q('What is a tax, and why do we pay it?',
          UL('A <b>tax</b> is money paid to the government by people and businesses.', 'It is collected by the <b>Kenya Revenue Authority (KRA)</b>.', 'It pays for <b>schools, hospitals, roads, security and water</b>.', 'Paying taxes honestly is a <b>duty</b> and shows responsibility.', 'Failing to pay can lead to <b>fines</b>.'),
          DIA('cycle', 'Where taxes go', centre='Taxes', nodes=['Citizens and businesses earn, sell and make profit', 'They pay taxes to the KRA', 'The Government receives the revenue', 'Public services: schools, roads, hospitals'], col='b')),
        Q('What types of taxes are paid in Kenya?',
          DIA('tree', 'Types of taxes', root='Taxes in Kenya', groups=[
              {'h': 'Taxes on income', 'items': ['Income tax (PAYE for employees)', 'Corporate tax on company profits'], 'col': 'b'},
              {'h': 'Taxes on goods and services', 'items': ['VAT: added to the price of most goods and services (16% in most cases)', 'Excise duty: alcohol, cigarettes, airtime'], 'col': 'g'},
              {'h': 'Levies', 'items': ['Fuel levy: added to the price of fuel; used to maintain roads'], 'col': 'a'}]),
          TB(['Tax', 'Paid on / by'],
             ['<b>Income tax</b>', 'What you earn (PAYE for employees)'],
             ['<b>Corporate tax</b>', 'Profits of companies'],
             ['<b>VAT</b> (Value Added Tax)', 'Added to the price of most goods and services'],
             ['<b>Excise duty</b>', 'Goods such as alcohol, cigarettes and airtime'],
             ['<b>Fuel levy</b>', 'Added to the price of fuel; used to maintain roads'])),
    ]
    R['5-2', 't4'] = [
        Q('What is e-Government?',
          UL('<b>e-Government</b> means government services you can use <b>online</b>.', 'It saves <b>time, travel and cost</b>.', 'It makes services faster and more open, and <b>reduces corruption</b>.', 'You need a digital device, internet and the right documents.', 'Always use the <b>official website</b> and keep your passwords private.')),
        Q('Which e-Government services are used in business?',
          TB(['Service', 'What you can do'],
             ['<b>eCitizen</b>', 'Business registration, licences and permits'],
             ['<b>KRA iTax</b>', 'Get a PIN, file returns and pay taxes online'],
             ['<b>NTSA</b>', 'Register and license motor vehicles; apply for driving licences'],
             ['<b>County portals</b>', 'Pay for trading licences and market fees'],
             ['<b>Public procurement and tender portals</b>', 'Apply for government supply tenders'])),
    ]
    R['5-2', 't5'] = [
        Q('How can a business comply with government regulations?',
          DIA('hub', 'Complying with regulations', centre='A compliant business', items=['Register the business and get the right licences', 'Pay taxes honestly and on time', 'Follow quality and safety standards', 'Obey labour laws: fair pay and safe conditions', 'Follow environmental rules on waste and pollution', 'Keep proper records and receipts'], col='g')),
        Q('Why is it important to comply?',
          UL('It <b>avoids fines</b>, closure and court cases.', 'It <b>builds customer trust</b>.', 'It helps the country <b>provide services</b>.', 'It <b>protects</b> workers, buyers and the environment.', 'It makes it easier to get <b>loans and tenders</b>.')),
    ]

    # ===================================================== 5.3 BUSINESS PLAN
    R['5-3', 't1'] = [
        Q('What is a business plan?',
          UL('A <b>written plan</b> of what a business will do and how.', 'It explains the idea, customers, products, marketing and money.', 'It is a <b>map</b> that guides the entrepreneur.', 'It can be <b>short and simple</b> for a small business.')),
        Q('Why is a business plan important to an entrepreneur?',
          DIA('hub', 'Importance of a business plan', centre='Business plan', items=['It guides decisions and keeps you focused', 'It helps you find problems before you spend money', 'It helps to get loans or investors', 'It helps to manage money and measure progress', 'It helps to reduce risk and plan for growth'], col='p'), kiq=True),
    ]
    R['5-3', 't2'] = [
        Q('What are the components of a business plan?',
          DIA('flow', 'Components of a business plan', steps=['Executive summary', 'Business description', 'Market and competitor analysis', 'Products and services', 'Marketing plan', 'Financial projection'], col='p', mix=True),
          TB(['Component', 'What it contains'],
             ['<b>Executive summary</b>', 'A short overview of the whole plan: the idea, the money needed and the expected result. Written last but placed first'],
             ['<b>Business description</b>', 'What the business is, where it is and who owns it'],
             ['<b>Market and competitor analysis</b>', 'Who the customers are and who the rivals are'],
             ['<b>Products and services</b>', 'What you sell'],
             ['<b>Marketing plan</b>', 'How you will reach customers'],
             ['<b>Financial projection</b>', 'Expected costs, income and profit'])),
        Q('What does market analysis look at?',
          LAB('A market in Kenya')),
    ]
    R['5-3', 't3'] = [
        Q('How is a business plan prepared?',
          DIA('flow', 'Preparing a business plan', steps=['Choose the business idea and give it a name', 'Research your customers and competitors', 'Describe your products and how you will promote them', 'List costs, prices and expected income', 'Write the plan section by section, then the summary', 'Review it with others and update it as things change'], col='b'), kiq=True),
        Q('How do you fill in a business plan template? (Amina\'s bakery)',
          TB(['Section', 'Amina\'s plan'],
             ['<b>Idea</b>', 'Sell bread and mandazi near a school'],
             ['<b>Customers</b>', 'About 400 pupils and staff'],
             ['<b>Competitor</b>', 'One kiosk selling bread at KES 60'],
             ['<b>Start-up money</b>', 'KES 30,000 for an oven, trays and flour'],
             ['<b>Expected profit</b>', 'KES 15,000 a month']),
          BOX('Start-up money KES 30,000 / expected profit KES 15,000 a month = the start-up cost is paid back in about <b>2 months</b>.', 'Check')),
    ]
    R['5-3', 't4'] = [
        Q('How is a business plan used in practice?',
          UL('<b>Follow</b> the plan, but update it when things change.', '<b>Compare</b> real sales and costs with the projection.', '<b>Show</b> it to lenders, partners and advisers.', '<b>Share</b> it with your team so everyone knows the goals.', 'Seek advice from a <b>resource person</b> or business mentor.')),
    ]
    return R
