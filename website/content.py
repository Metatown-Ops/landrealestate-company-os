"""Public content. Company facts come from company/profile.md and services.md."""
SERVICES = {
    "property-development": {
        "name": "Property Development",
        "short": "Development",
        "headline": "A place to begin.<br>Room to grow.",
        "intro": "A site, a possibility, a project taking shape. Start a conversation about property development with LandRealestate.",
        "image": "landscape.webp",
        "alt": "Rolling countryside with a winding access road",
        "description": "Land, location and the possibilities of a place.",
        "context": "Every site comes with its own context. Bringing the location, current information and your intended use together creates a clearer starting point for a development conversation.",
        "questions": [
            ("The location", "Identify the site address, surrounding uses and available access. Include a site plan or title reference where you have one."),
            ("The opportunity", "Describe the intended use and what you hope the project will achieve. Separate known site information from questions still to resolve."),
            ("The next stage", "Explain where the project stands today, who is involved and which decisions need attention next."),
        ],
        "materials": ["Site address and available site information", "Intended use and project objectives", "Current project stage and key dates", "Existing plans and the questions you want to discuss"],
        "brief": "Development project brief",
    },
    "real-estate-agency": {
        "name": "Real Estate Agency",
        "short": "Real estate",
        "headline": "Find your direction.<br>Make your next move.",
        "intro": "Buying, selling or considering your next property decision? Bring the property and your priorities into focus.",
        "image": "landscape.webp",
        "alt": "Landscape showing a patchwork of land and mature trees",
        "description": "Property decisions, grounded in what matters to you.",
        "context": "A useful property conversation starts with the place and the person behind the decision. Tell us what you are looking to do, the location that matters and the timing you have in mind.",
        "questions": [
            ("Your property", "Share an address or the area you are considering, the property type and any existing information."),
            ("Your priorities", "Describe whether you are looking to buy, sell or discuss a property. Identify the features or outcomes most important to you."),
            ("Your timing", "Set out your intended timing and the decisions you need to make, including any conditions affecting the next step."),
        ],
        "materials": ["Property address or preferred area", "Property type and key requirements", "Your objective and preferred timing", "Questions about the property or next step"],
        "brief": "Property enquiry brief",
    },
    "commercial-fitouts": {
        "name": "Commercial Fit-outs",
        "short": "Fit-outs",
        "headline": "Spaces that work.<br>Details that matter.",
        "intro": "A commercial space should begin with a clear brief. Tell us about your business, your space and the changes you have in mind.",
        "image": "commercial-interior.webp",
        "alt": "Light-filled commercial interior with oak joinery and a stone counter",
        "description": "Commercial interiors shaped around the way you work.",
        "context": "Space, operations and the customer experience all belong in the same conversation. A considered starting brief brings the existing premises, your requirements and the intended outcome together.",
        "questions": [
            ("The space", "Record the location, approximate area and current use. Existing plans and photos help explain how the premises work today."),
            ("The experience", "Describe how customers and staff will use the space. Note the changes, finishes or equipment that matter to your brief."),
            ("The practicalities", "Outline your preferred timing, access arrangements and any constraints you already know about."),
        ],
        "materials": ["Premises address and approximate area", "Existing plans and photos, where available", "Business use and intended spatial changes", "Preferred timing, budget range and known constraints"],
        "brief": "Commercial fit-out brief",
    },
}

# Publish a project only after the owner confirms its role, copy and asset permissions.
PROJECTS = []
