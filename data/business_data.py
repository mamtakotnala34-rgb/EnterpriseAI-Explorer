"""
Structured educational dataset for EnterpriseAI Explorer.
Contains organizational departments, AI use cases, AI technologies,
expected business benefits, and AI limitations & human responsibilities.
"""

DEPARTMENTS = {
    "marketing": {
        "id": "marketing",
        "name": "Marketing",
        "short_name": "Marketing",
        "tagline": "Understanding customers, personalizing outreach, and anticipating market shifts.",
        "icon": "megaphone",
        "color": "#2563eb",
        "introduction": (
            "The Marketing department connects an organization with its target audience, "
            "builds brand awareness, and generates customer demand. Modern marketing teams "
            "use AI to analyze large volumes of customer interactions and make data-driven "
            "campaign decisions rather than relying solely on intuition."
        ),
        "responsibilities": [
            "Conducting market research and analyzing consumer buying behavior",
            "Segmenting target audiences and designing promotional campaigns",
            "Managing digital advertising channels and brand positioning",
            "Tracking campaign effectiveness and customer engagement",
        ],
        "how_ai_is_used": (
            "AI helps marketing managers identify patterns across website clicks, purchase "
            "history, and social feedback. Instead of sending the same message to everyone, "
            "AI systems group customers by behavior, forecast upcoming trends, and deliver "
            "relevant content at the right time."
        ),
        "applications": [
            "Customer behavior analysis",
            "Personalized advertisements",
            "Market trend prediction",
            "AI-powered customer segmentation",
        ],
        "practical_examples": [
            "An e-commerce retailer groups shoppers into frequent buyers, price-sensitive browsers, and seasonal shoppers so each group receives tailored email offers.",
            "A consumer goods brand tracks search interest and social conversations to spot rising demand for eco-friendly packaging before competitors launch similar lines.",
        ],
        "expected_benefits": [
            "Better customer experience through relevant messaging",
            "Better resource utilization by focusing ad budgets on receptive audiences",
            "Improved decision-making for campaign timing and positioning",
            "Time savings in analyzing multi-channel campaign reports",
        ],
    },
    "sales": {
        "id": "sales",
        "name": "Sales",
        "short_name": "Sales",
        "tagline": "Prioritizing leads, forecasting revenue, and guiding customer conversations.",
        "icon": "trending-up",
        "color": "#4f46e5",
        "introduction": (
            "The Sales department converts prospective interest into revenue and maintains "
            "long-term client relationships. AI equips sales teams with insights on which "
            "prospects are most likely to buy, what products fit their needs, and how "
            "pipeline revenue is shaping up."
        ),
        "responsibilities": [
            "Qualifying incoming leads and managing the sales pipeline",
            "Conducting product demonstrations and negotiating contracts",
            "Forecasting quarterly and annual sales revenue",
            "Maintaining customer records and upselling or cross-selling solutions",
        ],
        "how_ai_is_used": (
            "AI evaluates historical deal outcomes, customer engagement signals, and "
            "account attributes inside CRM platforms. It scores leads so representatives "
            "focus on high-potential prospects first, recommends relevant add-on products, "
            "and helps managers estimate future sales volume."
        ),
        "applications": [
            "Sales forecasting",
            "Customer lead scoring",
            "Product recommendations",
            "AI-assisted customer relationship management (CRM)",
        ],
        "practical_examples": [
            "A B2B software sales team uses lead scoring to prioritize prospects who visited the pricing page multiple times and downloaded a product guide.",
            "A wholesale distributor's CRM suggests complementary supplies to a sales rep during a renewal call based on what similar businesses purchased.",
        ],
        "expected_benefits": [
            "Increased productivity by helping sales reps focus on high-priority leads",
            "Improved forecasting accuracy for quarterly revenue planning",
            "Better customer experience with relevant product suggestions",
            "Time savings through automated CRM notes and follow-up reminders",
        ],
    },
    "finance": {
        "id": "finance",
        "name": "Finance",
        "short_name": "Finance",
        "tagline": "Safeguarding financial integrity, automating accounting, and evaluating risk.",
        "icon": "shield-check",
        "color": "#0284c7",
        "introduction": (
            "The Finance department oversees budgeting, financial reporting, cash flow "
            "management, compliance, and risk control. Because financial workflows involve "
            "high transaction volumes and strict accuracy needs, AI plays a growing role "
            "in detecting anomalies and streamlining routine document processing."
        ),
        "responsibilities": [
            "Preparing budgets, cash flow projections, and financial statements",
            "Processing accounts payable, invoices, and expense reimbursements",
            "Monitoring transactions for fraud, errors, and compliance breaches",
            "Assessing credit, investment, and operational financial risks",
        ],
        "how_ai_is_used": (
            "AI models scan thousands of transactions in real time to flag unusual patterns "
            "that may indicate fraud, extract key fields from scanned invoices automatically, "
            "and analyze historical cash flows and economic indicators to support financial planning."
        ),
        "applications": [
            "Fraud detection",
            "Financial forecasting",
            "Automated invoice processing",
            "Credit and financial risk assessment",
        ],
        "practical_examples": [
            "A bank flags an unusual cross-border card transaction at 3:00 AM that deviates from a customer's normal spending pattern and requests verification.",
            "A corporate accounting team uses AI document reading to extract vendor names, dates, and line items from PDF invoices instead of typing them manually.",
        ],
        "expected_benefits": [
            "Reduced human errors in manual invoice and ledger entry",
            "Reduced operational costs via faster document verification",
            "Improved decision-making in credit and budget planning",
            "Time savings during monthly and quarterly financial closes",
        ],
    },
    "hr": {
        "id": "hr",
        "name": "Human Resources (HR)",
        "short_name": "HR",
        "tagline": "Supporting talent acquisition, workforce planning, and employee engagement.",
        "icon": "users",
        "color": "#7c3aed",
        "introduction": (
            "The Human Resources (HR) department manages recruitment, onboarding, "
            "training, performance management, and employee retention. AI assists HR teams "
            "by handling repetitive administrative tasks so HR professionals can devote more "
            "time to human connection, workplace culture, and strategic talent development."
        ),
        "responsibilities": [
            "Sourcing, screening, and interviewing job candidates",
            "Managing onboarding, employee records, and HR policy inquiries",
            "Evaluating performance reviews and identifying training needs",
            "Improving employee engagement, well-being, and retention",
        ],
        "how_ai_is_used": (
            "AI helps organize large applicant pools by matching skills to job descriptions, "
            "powers virtual assistants that answer routine employee policy questions, and "
            "identifies organizational patterns linked to employee turnover—always requiring "
            "fairness checks and human review."
        ),
        "applications": [
            "Resume screening",
            "Employee performance analysis",
            "Employee retention prediction",
            "Recruitment assistance",
        ],
        "practical_examples": [
            "An HR team receiving hundreds of applications for a graduate trainee role uses AI keyword and skill matching to organize profiles before recruiters review candidates.",
            "A recruitment chatbot answers applicant questions about interview stages and helps schedule convenient time slots automatically.",
        ],
        "expected_benefits": [
            "Time savings during high-volume hiring cycles",
            "Increased productivity for HR teams handling routine employee queries",
            "Improved decision-making for workforce training and retention programs",
            "Better candidate and employee experience through faster responses",
        ],
    },
    "operations": {
        "id": "operations",
        "name": "Operations",
        "short_name": "Operations",
        "tagline": "Maintaining quality, minimizing downtime, and optimizing daily production.",
        "icon": "cog",
        "color": "#1d4ed8",
        "introduction": (
            "The Operations department transforms inputs—raw materials, equipment, and "
            "labor—into finished goods or delivered services. AI supports operations managers "
            "by spotting equipment wear early, inspecting products consistently, and "
            "aligning production schedules with expected demand."
        ),
        "responsibilities": [
            "Planning production schedules and managing plant capacity",
            "Ensuring product and service quality standards are consistently met",
            "Maintaining machinery and minimizing unplanned equipment downtime",
            "Improving workflow efficiency and controlling operating costs",
        ],
        "how_ai_is_used": (
            "AI combines sensor readings from machinery, camera feeds on assembly lines, "
            "and historical production data. It alerts technicians before a machine breaks down, "
            "spots surface defects faster than manual spot checks, and recommends balanced "
            "shift and machine schedules."
        ),
        "applications": [
            "Demand forecasting",
            "Quality inspection",
            "Predictive maintenance",
            "Production optimization",
        ],
        "practical_examples": [
            "A bottling plant monitors motor vibration and temperature sensors with AI to schedule maintenance over the weekend before a bearing fails mid-shift.",
            "An electronics manufacturer places cameras above assembly belts so Computer Vision spots misaligned solder joints immediately.",
        ],
        "expected_benefits": [
            "Reduced operational costs from fewer unexpected machine breakdowns",
            "Reduced human errors in repetitive visual quality checks",
            "Better resource utilization across machines, energy, and staff shifts",
            "Improved forecasting accuracy for daily production targets",
        ],
    },
    "supply_chain": {
        "id": "supply_chain",
        "name": "Supply Chain",
        "short_name": "Supply Chain",
        "tagline": "Coordinating inventory, logistics routes, and resilient supplier networks.",
        "icon": "truck",
        "color": "#6d28d9",
        "introduction": (
            "The Supply Chain department oversees the end-to-end flow of materials and "
            "finished products from suppliers through warehouses to customers. Because delays "
            "or stock imbalances ripple across the whole business, AI helps supply chain "
            "managers anticipate disruptions and coordinate logistics efficiently."
        ),
        "responsibilities": [
            "Managing warehouse inventory levels and safety stock across locations",
            "Coordinating freight, fleet routing, and last-mile delivery",
            "Selecting suppliers and monitoring vendor reliability and lead times",
            "Balancing procurement plans with regional customer demand",
        ],
        "how_ai_is_used": (
            "AI analyzes point-of-sale trends, supplier delivery histories, traffic patterns, "
            "and external risk signals. It recommends when and where to restock inventory, "
            "plans shorter delivery routes, and alerts procurement teams to potential supplier delays."
        ),
        "applications": [
            "Inventory management",
            "Delivery route optimization",
            "Demand prediction",
            "Supplier risk analysis",
        ],
        "practical_examples": [
            "A retail chain uses AI to adjust regional warehouse stock ahead of monsoon season so essential items neither run out nor sit unsold.",
            "A logistics coordinator dynamically sequences delivery stops based on traffic updates, package priority, and vehicle capacity.",
        ],
        "expected_benefits": [
            "Reduced operational costs from lower fuel usage and balanced stock",
            "Improved forecasting accuracy across regional warehouses",
            "Better resource utilization for delivery fleets and storage space",
            "Improved decision-making when responding to supplier disruptions",
        ],
    },
}


TECHNOLOGIES = {
    "prediction": {
        "id": "prediction",
        "name": "Prediction",
        "short_name": "Prediction",
        "badge_color": "#2563eb",
        "meaning": (
            "Prediction (also called predictive analytics or machine learning forecasting) "
            "uses historical business data to estimate future outcomes, probabilities, or trends."
        ),
        "how_it_works": [
            "Collect historical records (such as past sales, machine sensor logs, or payment history).",
            "Identify patterns and relationships between input factors (e.g., season, price, usage) and past results.",
            "Apply those learned patterns to new data to estimate what is likely to happen next—always accompanied by uncertainty that managers must weigh.",
        ],
        "departments": ["marketing", "sales", "finance", "hr", "operations", "supply_chain"],
        "practical_examples": [
            "Predicting next quarter's product demand so warehouses order appropriate stock.",
            "Estimating which sales leads are most likely to convert into paying customers.",
            "Forecasting when factory equipment is likely to need maintenance based on vibration trends.",
            "Flagging financial transactions whose pattern resembles historical fraud cases.",
        ],
        "demo": {
            "scenario": "Seasonal Demand Forecasting",
            "input_label": "Historical Monthly Orders + Upcoming Holiday Season + Planned Promotion",
            "process_note": "Compares current indicators with past 3 years of seasonal sales patterns.",
            "output_label": "Estimated demand range for next month with confidence band for manager review.",
        },
    },
    "recommendation": {
        "id": "recommendation",
        "name": "Recommendation",
        "short_name": "Recommendation",
        "badge_color": "#4f46e5",
        "meaning": (
            "Recommendation systems suggest suitable products, services, content, or next-best "
            "actions based on customer preferences, past behavior, and similarities across users."
        ),
        "how_it_works": [
            "Track user preferences and interactions (purchases, clicks, ratings, or profile details).",
            "Find similarities between items (products often bought together) or between customers with comparable tastes.",
            "Rank and present the most relevant options tailored to the individual customer or business user.",
        ],
        "departments": ["marketing", "sales", "supply_chain"],
        "practical_examples": [
            "E-commerce storefronts displaying 'Customers who bought this also bought...' suggestions.",
            "Streaming platforms recommending courses, movies, or music tailored to viewing history.",
            "CRM tools suggesting the best cross-sell bundle or follow-up action to a sales representative.",
            "Marketing platforms selecting which promotional offer best fits a customer segment.",
        ],
        "demo": {
            "scenario": "E-Commerce Cross-Sell Suggestion",
            "input_label": "Customer Cart: Office Laptop + Customer Segment: Remote Professional",
            "process_note": "Matches purchase context with patterns from similar buyers and product compatibility.",
            "output_label": "Suggested add-ons: Laptop Sleeve, Wireless Mouse, Extended Warranty.",
        },
    },
    "nlp": {
        "id": "nlp",
        "name": "Natural Language Processing (NLP)",
        "short_name": "NLP",
        "badge_color": "#7c3aed",
        "meaning": (
            "Natural Language Processing (NLP) enables computers to read, understand, summarize, "
            "and respond to human language in text or speech form."
        ),
        "how_it_works": [
            "Break sentences into words, phrases, and grammatical structure.",
            "Identify key entities (names, dates, invoice numbers), overall intent, or customer sentiment (positive, neutral, negative).",
            "Generate structured summaries, route requests, or produce clear conversational responses.",
        ],
        "departments": ["marketing", "sales", "finance", "hr", "supply_chain"],
        "practical_examples": [
            "Customer support chatbots answering common order-tracking and return policy questions.",
            "HR tools extracting skills and qualifications from resumes and job descriptions.",
            "Finance systems reading vendor details and line items from emailed PDF invoices.",
            "Marketing teams analyzing thousands of product reviews to summarize customer complaints.",
        ],
        "demo": {
            "scenario": "Customer Review & Ticket Analysis",
            "input_label": "Customer Message: 'Delivery was fast, but the outer box arrived torn and one item is missing.'",
            "process_note": "Extracts sentiment (mixed/urgent), topic (damaged packaging, missing item), and order intent.",
            "output_label": "Auto-tagged as 'Priority Support — Missing Item', drafted polite apology for agent approval.",
        },
    },
    "computer_vision": {
        "id": "computer_vision",
        "name": "Computer Vision",
        "short_name": "Computer Vision",
        "badge_color": "#0284c7",
        "meaning": (
            "Computer Vision allows software to analyze and interpret visual information from "
            "images, scanned documents, and live video feeds."
        ),
        "how_it_works": [
            "Capture visual input using cameras, scanners, or warehouse sensors.",
            "Detect edges, shapes, colors, textures, barcodes, or text regions within each frame.",
            "Compare detected patterns against trained reference examples to classify items or spot defects.",
        ],
        "departments": ["finance", "operations", "supply_chain"],
        "practical_examples": [
            "Factory cameras spotting scratches, dents, or missing labels on assembly lines.",
            "Warehouse scanners reading damaged shipping labels and checking pallet volume.",
            "Retail shelves monitored by cameras to detect out-of-stock products.",
            "Finance workflows reading scanned paper receipts and expense bills accurately.",
        ],
        "demo": {
            "scenario": "Factory Assembly Quality Check",
            "input_label": "High-resolution camera image of packaged consumer product on conveyor belt.",
            "process_note": "Compares seal alignment, label position, and surface finish against quality standards.",
            "output_label": "Flags 'Misaligned Cap Seal' and diverts unit for human quality inspector verification.",
        },
    },
}


USE_CASES = [
    # Marketing (4)
    {
        "id": "mkt-behavior-analysis",
        "name": "Customer Behavior Analysis",
        "department": "marketing",
        "technology": "prediction",
        "problem": "Marketing teams struggle to understand why website visitors browse without purchasing or why repeat customers become inactive.",
        "how_ai_works": "AI tracks anonymized clickstreams, page dwell time, and purchase intervals to spot patterns linked to buying or churn.",
        "example": "An online apparel store discovers that shoppers who abandon carts after viewing shipping details respond well to free-shipping threshold reminders.",
        "expected_outcome": "Improved decision-making around website design, timing of outreach, and better customer experience.",
    },
    {
        "id": "mkt-personalized-ads",
        "name": "Personalized Advertisements",
        "department": "marketing",
        "technology": "recommendation",
        "problem": "Generic mass advertisements waste marketing budgets and annoy customers with irrelevant promotions.",
        "how_ai_works": "Recommendation models match each audience segment's browsing interests and past purchases to the most relevant product creatives and offers.",
        "example": "A fitness brand shows running shoe ads to runners and yoga mat promotions to studio-class subscribers rather than promoting every item to everyone.",
        "expected_outcome": "Better resource utilization of advertising spend and improved customer engagement.",
    },
    {
        "id": "mkt-trend-prediction",
        "name": "Market Trend Prediction",
        "department": "marketing",
        "technology": "nlp",
        "problem": "By the time traditional annual surveys reveal shifting consumer preferences, competitors may already dominate the new trend.",
        "how_ai_works": "NLP scans public social discussions, product reviews, and search queries to detect rising topics and changing customer sentiment early.",
        "example": "A beverage company notices growing online conversations around low-sugar botanical drinks and tests a new product line earlier.",
        "expected_outcome": "Faster strategic responsiveness and improved forecasting accuracy for product launches.",
    },
    {
        "id": "mkt-customer-segmentation",
        "name": "AI-Powered Customer Segmentation",
        "department": "marketing",
        "technology": "prediction",
        "problem": "Simple demographic groups (like age or city) often miss differences in how customers actually buy.",
        "how_ai_works": "AI clusters customers by purchase frequency, basket size, discount sensitivity, and channel preference to form actionable behavioral segments.",
        "example": "A grocery chain separates weekend bulk family shoppers from weekday quick-meal buyers to tailor loyalty app rewards.",
        "expected_outcome": "More relevant campaign targeting and better customer experience.",
    },
    # Sales (4)
    {
        "id": "sls-sales-forecasting",
        "name": "Sales Forecasting",
        "department": "sales",
        "technology": "prediction",
        "problem": "Manual spreadsheet forecasts from sales reps can be overly optimistic or inconsistent, making inventory and hiring plans difficult.",
        "how_ai_works": "AI combines historical close rates, deal age, customer engagement, and seasonality to project realistic revenue ranges.",
        "example": "A regional sales director reviews weekly AI pipeline projections that highlight deals at risk of slipping into next quarter.",
        "expected_outcome": "Improved forecasting accuracy and more reliable executive planning.",
    },
    {
        "id": "sls-lead-scoring",
        "name": "Customer Lead Scoring",
        "department": "sales",
        "technology": "prediction",
        "problem": "Sales representatives waste hours calling low-intent inquiries while high-potential prospects wait too long for a response.",
        "how_ai_works": "Predictive scoring compares each new lead's company size, industry, and digital interactions against past won deals to rank conversion likelihood.",
        "example": "An enterprise software team prioritizes leads who attended a live webinar and requested a custom security checklist.",
        "expected_outcome": "Increased productivity and faster response times for promising prospects.",
    },
    {
        "id": "sls-product-recommendations",
        "name": "Product Recommendations",
        "department": "sales",
        "technology": "recommendation",
        "problem": "Sales reps and online storefronts may overlook relevant cross-sell or upgrade options suited to a buyer's specific situation.",
        "how_ai_works": "Recommendation engines analyze past order combinations and similar customer profiles to suggest helpful complementary items.",
        "example": "A B2B office equipment rep receives an automated suggestion to include toner cartridges and a maintenance plan when quoting a printer.",
        "expected_outcome": "Better customer experience through complete solutions and potential growth in order value.",
    },
    {
        "id": "sls-crm-assistant",
        "name": "AI-Assisted Customer Relationship Management (CRM)",
        "department": "sales",
        "technology": "nlp",
        "problem": "Salespeople spend excessive time typing call notes and searching email threads instead of speaking with clients.",
        "how_ai_works": "NLP summarizes customer meeting transcripts, extracts action items, and drafts follow-up email templates inside the CRM.",
        "example": "After a 30-minute client call, the CRM suggests a structured summary and reminds the rep to send pricing details by Friday.",
        "expected_outcome": "Significant time savings and fewer missed customer follow-ups.",
    },
    # Finance (4)
    {
        "id": "fin-fraud-detection",
        "name": "Fraud Detection",
        "department": "finance",
        "technology": "prediction",
        "problem": "Rule-based checks alone struggle to catch new, subtle patterns of payment fraud or unauthorized account activity quickly.",
        "how_ai_works": "AI learns normal transaction behavior for accounts and scores incoming transactions in real time for suspicious deviations.",
        "example": "A payment processor temporarily holds an unusual high-value transfer from a brand-new device until the account owner confirms it.",
        "expected_outcome": "Reduced financial losses, fewer false alarms for legitimate customers, and stronger security.",
    },
    {
        "id": "fin-financial-forecasting",
        "name": "Financial Forecasting",
        "department": "finance",
        "technology": "prediction",
        "problem": "Static annual budgets quickly become outdated when supplier prices, currency rates, or sales volumes shift.",
        "how_ai_works": "Predictive models analyze historical cash inflows, expense cycles, and external indicators to generate rolling cash flow scenarios.",
        "example": "A CFO uses scenario forecasting to compare cash reserves under conservative and optimistic sales assumptions before approving capital spending.",
        "expected_outcome": "Improved decision-making and stronger working capital planning.",
    },
    {
        "id": "fin-invoice-processing",
        "name": "Automated Invoice Processing",
        "department": "finance",
        "technology": "nlp",
        "problem": "Manually typing vendor details, tax amounts, and line items from hundreds of PDFs or paper bills is slow and error-prone.",
        "how_ai_works": "Computer Vision and NLP read scanned or emailed invoices, extract key fields, and match them against purchase orders for accountant approval.",
        "example": "An accounts payable team processes routine utility and supplier invoices in minutes while focusing human review on mismatched amounts.",
        "expected_outcome": "Time savings, reduced human errors, and lower administrative processing costs.",
    },
    {
        "id": "fin-risk-assessment",
        "name": "Credit & Financial Risk Assessment",
        "department": "finance",
        "technology": "prediction",
        "problem": "Evaluating creditworthiness or corporate borrower risk solely on a single static score can miss early warning signs.",
        "how_ai_works": "AI evaluates payment timeliness, debt ratios, cash-flow stability, and industry trends to support credit limit decisions—under strict human oversight.",
        "example": "A commercial lender flags a supplier's rising late-payment pattern so risk officers can review credit terms proactively.",
        "expected_outcome": "Improved decision-making and better risk visibility for finance leaders.",
    },
    # HR (4)
    {
        "id": "hr-resume-screening",
        "name": "Resume Screening",
        "department": "hr",
        "technology": "nlp",
        "problem": "Popular job postings attract hundreds of resumes, making thorough manual initial sorting slow and inconsistent.",
        "how_ai_works": "NLP parses resumes to identify relevant skills, certifications, and project experience aligned with job requirements for recruiter review.",
        "example": "A campus recruitment team organizes 600 analyst applications by required Excel, SQL, and internship criteria before recruiters shortlist candidates.",
        "expected_outcome": "Time savings during initial screening and faster responses to applicants (requires bias audits).",
    },
    {
        "id": "hr-performance-analysis",
        "name": "Employee Performance Analysis",
        "department": "hr",
        "technology": "nlp",
        "problem": "Managers often struggle to synthesize scattered project feedback and identify team skill gaps across large departments.",
        "how_ai_works": "NLP summarizes anonymized peer feedback themes and training records to highlight coaching opportunities and skill needs.",
        "example": "An HR business partner spots that multiple regional teams request advanced project-planning workshops and designs a targeted training program.",
        "expected_outcome": "Improved decision-making for learning & development budgets and fairer feedback summaries.",
    },
    {
        "id": "hr-retention-prediction",
        "name": "Employee Retention Prediction",
        "department": "hr",
        "technology": "prediction",
        "problem": "Unexpected resignations disrupt team projects and create high replacement and onboarding costs.",
        "how_ai_works": "AI analyzes aggregated workforce trends—such as commute distance, role tenure without growth, or overtime spikes—to flag department-level attrition risks.",
        "example": "HR notices rising turnover risk in a high-overtime support division and recommends hiring temporary staff and reviewing shift balance.",
        "expected_outcome": "Better workforce planning and proactive retention initiatives led by managers.",
    },
    {
        "id": "hr-recruitment-assistance",
        "name": "Recruitment Assistance",
        "department": "hr",
        "technology": "nlp",
        "problem": "Candidates often drop out of hiring processes when routine status questions or interview scheduling take days.",
        "how_ai_works": "Conversational NLP assistants answer standard role questions, collect availability, and coordinate interview slots on recruiter calendars.",
        "example": "An applicant applying at night gets immediate answers about hybrid work policy and selects a convenient interview slot.",
        "expected_outcome": "Better candidate experience and increased productivity for HR coordinators.",
    },
    # Operations (4)
    {
        "id": "ops-demand-forecasting",
        "name": "Demand Forecasting",
        "department": "operations",
        "technology": "prediction",
        "problem": "Producing too much ties up cash and warehouse space, while producing too little causes missed customer orders.",
        "how_ai_works": "Predictive models combine past order volume, promotional calendars, and seasonal patterns to estimate short-term production needs.",
        "example": "A packaged food manufacturer adjusts weekly batch sizes ahead of regional festivals based on AI demand projections.",
        "expected_outcome": "Improved forecasting accuracy and reduced waste from overproduction.",
    },
    {
        "id": "ops-quality-inspection",
        "name": "Visual Quality Inspection",
        "department": "operations",
        "technology": "computer_vision",
        "problem": "Human inspectors reviewing thousands of fast-moving items per hour experience eye fatigue and can miss tiny defects.",
        "how_ai_works": "High-speed cameras capture product images and Computer Vision models flag cracks, missing parts, or misprinted labels in real time.",
        "example": "A pharmaceutical packaging line checks every blister pack for missing tablets or crooked seals before boxing.",
        "expected_outcome": "Reduced human errors, consistent quality control, and lower product recall risk.",
    },
    {
        "id": "ops-predictive-maintenance",
        "name": "Predictive Maintenance",
        "department": "operations",
        "technology": "prediction",
        "problem": "Waiting until factory equipment breaks halts production, while replacing parts too early wastes money.",
        "how_ai_works": "AI monitors machine vibration, temperature, and acoustic sensor data to detect subtle wear patterns before failure occurs.",
        "example": "A textile mill receives an early alert on a loom motor showing abnormal heat buildup and schedules repair during planned downtime.",
        "expected_outcome": "Reduced operational costs, less unplanned downtime, and safer operations.",
    },
    {
        "id": "ops-production-optimization",
        "name": "Production Schedule Optimization",
        "department": "operations",
        "technology": "prediction",
        "problem": "Coordinating machine changeovers, labor shifts, and raw material availability across multiple lines is highly complex.",
        "how_ai_works": "AI evaluates machine speeds, setup times, and order deadlines to suggest production sequences that minimize idle time and bottlenecks.",
        "example": "A custom furniture plant groups orders using the same wood finish together to cut machine cleaning changeovers.",
        "expected_outcome": "Better resource utilization and higher on-time order completion.",
    },
    # Supply Chain (4)
    {
        "id": "sc-inventory-management",
        "name": "Inventory Management",
        "department": "supply_chain",
        "technology": "prediction",
        "problem": "Fixed reorder rules often leave fast-selling products out of stock while slow-moving items overcrowd shelves.",
        "how_ai_works": "AI tracks daily sales velocity, supplier lead times, and storage capacity to recommend dynamic reorder points and safety stock levels.",
        "example": "A pharmacy chain automatically adjusts reorder quantities across city branches based on local seasonal demand.",
        "expected_outcome": "Reduced holding costs, fewer stockouts, and better warehouse space utilization.",
    },
    {
        "id": "sc-route-optimization",
        "name": "Delivery Route Optimization",
        "department": "supply_chain",
        "technology": "prediction",
        "problem": "Static delivery routes waste fuel and miss delivery windows when traffic, weather, or last-minute orders change.",
        "how_ai_works": "AI calculates optimal stop sequences considering live traffic forecasts, truck capacity, and customer time windows.",
        "example": "A beverage distributor reorders morning delivery stops dynamically to avoid highway construction and keep cold-chain trucks on schedule.",
        "expected_outcome": "Reduced fuel and operational costs, time savings, and more reliable deliveries.",
    },
    {
        "id": "sc-demand-prediction",
        "name": "Supply Chain Demand Prediction",
        "department": "supply_chain",
        "technology": "prediction",
        "problem": "Sudden shifts in regional demand create the 'bullwhip effect,' distorting orders placed with upstream suppliers.",
        "how_ai_works": "Predictive analytics links retail point-of-sale signals, weather forecasts, and macroeconomic trends to upstream replenishment plans.",
        "example": "An appliance distributor shifts inventory toward coastal warehouses ahead of predicted summer heatwaves.",
        "expected_outcome": "Improved forecasting accuracy across the supply network and smoother supplier coordination.",
    },
    {
        "id": "sc-supplier-risk",
        "name": "Supplier Risk Analysis",
        "department": "supply_chain",
        "technology": "nlp",
        "problem": "Companies often learn about a key supplier's financial trouble, factory fire, or port strike too late to secure alternatives.",
        "how_ai_works": "NLP monitors news feeds, shipping advisories, and supplier performance logs to alert procurement teams about emerging disruptions.",
        "example": "A procurement manager receives an early warning about port congestion affecting a component supplier and activates a backup vendor.",
        "expected_outcome": "Improved decision-making, stronger supply chain resilience, and reduced disruption impact.",
    },
]


BENEFITS = [
    {
        "id": "cost-reduction",
        "title": "Reduced Operational Costs",
        "icon": "wallet",
        "impact_level": "High Potential Impact",
        "summary": "Minimizes waste, unnecessary overtime, unplanned repairs, and inefficient ad or fuel spending.",
        "departments": ["operations", "supply_chain", "finance", "marketing"],
    },
    {
        "id": "decision-making",
        "title": "Improved Decision-Making",
        "icon": "compass",
        "impact_level": "Core Strategic Value",
        "summary": "Equips managers with evidence-based insights and scenario comparisons rather than guesswork.",
        "departments": ["marketing", "sales", "finance", "hr", "operations", "supply_chain"],
    },
    {
        "id": "productivity",
        "title": "Increased Productivity",
        "icon": "zap",
        "impact_level": "High Potential Impact",
        "summary": "Automates repetitive sorting, drafting, and data entry so employees focus on high-value work.",
        "departments": ["sales", "hr", "finance", "operations"],
    },
    {
        "id": "customer-experience",
        "title": "Better Customer Experience",
        "icon": "heart",
        "impact_level": "High Potential Impact",
        "summary": "Delivers faster support replies, relevant product recommendations, and reliable delivery timelines.",
        "departments": ["marketing", "sales", "supply_chain"],
    },
    {
        "id": "forecasting",
        "title": "Improved Forecasting Accuracy",
        "icon": "line-chart",
        "impact_level": "Core Analytical Value",
        "summary": "Combines multiple historical and seasonal signals to make sales, cash, and demand plans more realistic.",
        "departments": ["sales", "finance", "operations", "supply_chain"],
    },
    {
        "id": "time-savings",
        "title": "Time Savings",
        "icon": "clock",
        "impact_level": "Immediate Operational Benefit",
        "summary": "Accelerates document reading, candidate shortlisting, call summaries, and routine report preparation.",
        "departments": ["finance", "hr", "sales", "marketing"],
    },
    {
        "id": "fewer-errors",
        "title": "Reduced Human Errors",
        "icon": "check-circle",
        "impact_level": "Quality & Compliance Value",
        "summary": "Lowers manual data-entry mistakes in invoices and catches subtle visual defects on busy production lines.",
        "departments": ["finance", "operations", "supply_chain"],
    },
    {
        "id": "resource-utilization",
        "title": "Better Resource Utilization",
        "icon": "layers",
        "impact_level": "Efficiency Value",
        "summary": "Allocates budgets, delivery vehicles, warehouse inventory, and factory equipment where they matter most.",
        "departments": ["marketing", "operations", "supply_chain"],
    },
]


DEPARTMENT_BENEFITS = [
    {
        "department_id": "marketing",
        "department_name": "Marketing",
        "primary_benefit": "Better Customer Experience & Targeted Ad Spend",
        "focus_areas": ["Better Customer Experience", "Better Resource Utilization", "Improved Decision-Making"],
        "qualitative_scores": {
            "Cost Efficiency": 4,
            "Decision Support": 5,
            "Time Savings": 4,
            "Customer Value": 5,
        },
        "expected_note": "Expected to help marketers tailor campaigns and reduce wasted impressions when guided by clear brand strategy.",
    },
    {
        "department_id": "sales",
        "department_name": "Sales",
        "primary_benefit": "Increased Rep Productivity & Pipeline Visibility",
        "focus_areas": ["Increased Productivity", "Improved Forecasting Accuracy", "Time Savings"],
        "qualitative_scores": {
            "Cost Efficiency": 3,
            "Decision Support": 5,
            "Time Savings": 5,
            "Customer Value": 4,
        },
        "expected_note": "Expected to help sales teams prioritize promising leads and spend more time building client relationships.",
    },
    {
        "department_id": "finance",
        "department_name": "Finance",
        "primary_benefit": "Reduced Human Errors & Faster Compliance Checks",
        "focus_areas": ["Reduced Human Errors", "Time Savings", "Improved Decision-Making"],
        "qualitative_scores": {
            "Cost Efficiency": 4,
            "Decision Support": 5,
            "Time Savings": 5,
            "Customer Value": 3,
        },
        "expected_note": "Expected to streamline invoice reconciliation and support earlier detection of unusual financial activity.",
    },
    {
        "department_id": "hr",
        "department_name": "Human Resources (HR)",
        "primary_benefit": "Time Savings in Screening & Workforce Insights",
        "focus_areas": ["Time Savings", "Increased Productivity", "Improved Decision-Making"],
        "qualitative_scores": {
            "Cost Efficiency": 3,
            "Decision Support": 4,
            "Time Savings": 5,
            "Customer Value": 4,
        },
        "expected_note": "Expected to reduce administrative bottlenecks in hiring while keeping empathy and final selection with humans.",
    },
    {
        "department_id": "operations",
        "department_name": "Operations",
        "primary_benefit": "Reduced Operational Costs & Consistent Quality",
        "focus_areas": ["Reduced Operational Costs", "Reduced Human Errors", "Better Resource Utilization"],
        "qualitative_scores": {
            "Cost Efficiency": 5,
            "Decision Support": 4,
            "Time Savings": 4,
            "Customer Value": 4,
        },
        "expected_note": "Expected to limit unplanned equipment downtime and support reliable quality inspections on production lines.",
    },
    {
        "department_id": "supply_chain",
        "department_name": "Supply Chain",
        "primary_benefit": "Improved Forecasting Accuracy & Route Efficiency",
        "focus_areas": ["Improved Forecasting Accuracy", "Reduced Operational Costs", "Better Resource Utilization"],
        "qualitative_scores": {
            "Cost Efficiency": 5,
            "Decision Support": 5,
            "Time Savings": 4,
            "Customer Value": 4,
        },
        "expected_note": "Expected to help balance warehouse stock levels and reduce delivery delays during changing demand.",
    },
]


LIMITATIONS = [
    {
        "id": "privacy-security",
        "title": "Data Privacy and Security Risks",
        "icon": "lock",
        "description": "AI systems process sensitive customer, financial, and employee records, increasing exposure if data is mishandled or breached.",
        "business_example": "Uploading confidential client contracts or employee performance reviews into unapproved external AI tools risks data leaks.",
    },
    {
        "id": "bias-fairness",
        "title": "Biased or Unfair AI Decisions",
        "icon": "scale",
        "description": "If historical data reflects past human biases, AI models can unintentionally repeat or amplify unfair treatment.",
        "business_example": "A resume-screening model trained on past hiring records might unfairly rank qualified candidates from underrepresented backgrounds lower.",
    },
    {
        "id": "incorrect-outputs",
        "title": "Incorrect Predictions and Outputs",
        "icon": "alert-triangle",
        "description": "AI systems generate probabilistic estimates, not guarantees—and language models can produce confident-sounding errors.",
        "business_example": "During sudden market shocks (like a pandemic or trade disruption), demand forecasts trained on normal years can fail badly.",
    },
    {
        "id": "high-costs",
        "title": "High Implementation Costs",
        "icon": "dollar-sign",
        "description": "Licensing software, cleaning data, integrating legacy systems, and training employees require substantial budget and time.",
        "business_example": "A mid-sized manufacturer may find that upgrading old machinery with sensors costs more than the short-term savings.",
    },
    {
        "id": "data-quality",
        "title": "Dependence on Data Quality",
        "icon": "database",
        "description": "Incomplete, outdated, or inconsistent company records lead directly to unreliable AI outputs ('garbage in, garbage out').",
        "business_example": "If sales reps enter inaccurate deal notes in a CRM, lead-scoring and revenue forecasts become misleading.",
    },
    {
        "id": "lack-judgment",
        "title": "Lack of Human Judgment and Emotional Understanding",
        "icon": "heart-handshake",
        "description": "AI cannot grasp company values, ethical nuances, empathy, negotiation context, or unusual exceptions.",
        "business_example": "An AI credit tool may reject a loyal small-business client facing a temporary, explainable delay without understanding the relationship.",
    },
    {
        "id": "maintenance",
        "title": "Technical and Maintenance Challenges",
        "icon": "wrench",
        "description": "Customer habits and market conditions change over time, meaning AI models lose accuracy unless continuously updated.",
        "business_example": "A fraud model tuned two years ago will miss newer scam techniques unless risk engineers retrain and monitor it.",
    },
]


HUMAN_RESPONSIBILITIES = [
    {
        "title": "Verify Important AI-Generated Results",
        "description": "Employees and analysts should cross-check critical forecasts, financial extractions, and automated summaries against source evidence.",
    },
    {
        "title": "Managers Make Final Business Decisions",
        "description": "Accountability cannot be delegated to software. Hiring, credit approvals, pricing, and strategic investments require human sign-off.",
    },
    {
        "title": "Protect Customer and Employee Data",
        "description": "Organizations must enforce strict access controls, anonymization, and privacy compliance before feeding data into AI tools.",
    },
    {
        "title": "Monitor AI Systems Regularly",
        "description": "Teams should track prediction accuracy, audit for unfair bias across groups, and update models as business conditions evolve.",
    },
    {
        "title": "Maintain Human Supervision",
        "description": "Keep 'human-in-the-loop' checkpoints for high-impact decisions such as customer escalations, safety inspections, and employee evaluations.",
    },
    {
        "title": "Use AI Ethically and Responsibly",
        "description": "Be transparent with customers and staff about where AI is used, provide avenues for appeal, and align automation with organizational values.",
    },
]


ETHICS_SCENARIOS = [
    {
        "id": "hiring",
        "title": "HR Resume Shortlisting",
        "situation": "An automated screening tool ranks 400 job applicants and rejects 350 automatically without recruiter review.",
        "key_risks": ["Biased or unfair AI decisions", "Lack of human judgment and emotional understanding", "Dependence on data quality"],
        "human_action": "Use AI only to organize skills for recruiters, audit ranking criteria for fairness, and ensure human reviewers assess non-traditional career paths.",
    },
    {
        "id": "credit",
        "title": "Finance Credit Limit Approval",
        "situation": "A risk model recommends cutting a long-standing retail partner's credit line immediately after one late payment.",
        "key_risks": ["Lack of human judgment and emotional understanding", "Incorrect predictions and outputs"],
        "human_action": "A finance manager contacts the client to understand the context (e.g., temporary billing dispute) before making the final credit decision.",
    },
    {
        "id": "pricing",
        "title": "Marketing & Sales Data Personalization",
        "situation": "A marketing team wants to upload raw customer names, emails, and purchase histories into an unverified public AI tool.",
        "key_risks": ["Data privacy and security risks", "Technical and maintenance challenges"],
        "human_action": "Block raw personal data uploads, use approved enterprise tools with anonymized identifiers, and comply with data protection policies.",
    },
]
