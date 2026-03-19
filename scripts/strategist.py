#!/usr/bin/env python3
"""
Strategist Agent - Analyzes product and extracts marketing strategy
"""

import os
from scripts.utils import load_campaign_config, save_stage_output

def run_strategist(campaign_name, input_file=None):
    """Run Strategist stage to analyze product and create marketing strategy"""
    
    config = load_campaign_config(campaign_name)
    product = config['product']
    product_type = config['type']
    
    print(f"🔍 Analyzing product: {product}")
    print(f"   Type: {product_type}")
    
    # Read product info if provided
    product_info = ""
    if input_file and os.path.exists(input_file):
        with open(input_file, 'r', encoding='utf-8') as f:
            product_info = f.read()
        print(f"   Input file: {input_file}")
    
    # Generate strategy template
    # In real implementation, this would call LLM API
    strategy_content = generate_strategy_template(product, product_type, product_info)
    
    # Save output
    output_file = save_stage_output(campaign_name, 'strategy', strategy_content)
    
    print(f"\n✅ Strategy saved to: {output_file}")
    print("\n" + "="*60)
    print(strategy_content[:500] + "..." if len(strategy_content) > 500 else strategy_content)
    print("="*60)
    
    return strategy_content

def generate_strategy_template(product, product_type, product_info):
    """Generate strategy document template"""
    
    templates = {
        'book': f"""# Marketing Strategy: {product}

## Product Analysis

**Product Type**: Book
**Title**: {product}
**Category**: [To be filled - e.g., Self-help, Business, Fiction]

## Core Selling Points

1. **[Primary USP]**
   - What makes this book unique?
   - What problem does it solve?

2. **[Secondary USP]**
   - Additional benefits
   - Differentiation from competitors

3. **[Proof Points]**
   - Author credentials
   - Awards/recognition
   - Social proof (reviews, bestseller status)

## Target Audience

**Primary Persona**:
- Demographics: [Age, occupation, location]
- Psychographics: [Values, interests, lifestyle]
- Pain Points: [What frustrates them?]
- Goals: [What do they want to achieve?]

**Secondary Persona**:
- [Define secondary audience if applicable]

## Emotional Anchor

**Core Emotion**: [e.g., Hope, Fear of missing out, Aspiration, Relief]

**Before State**: How do they feel before reading/using the product?
**After State**: How will they feel after?

## Messaging Strategy

**Key Message**: One sentence that captures the essence

**Supporting Messages**:
1. [Message 1]
2. [Message 2]
3. [Message 3]

**Tone of Voice**: [e.g., Professional but warm, Aspirational, Conversational]

## Competitive Positioning

**Direct Competitors**: [List 2-3 similar books]
**Differentiation**: How is this book different/better?

## Call to Action

**Primary CTA**: [e.g., "Buy now", "Get the book", "Start reading"]
**Incentive**: [Any special offer, bonus, or urgency element]
""",
        'product': f"""# Marketing Strategy: {product}

## Product Analysis

**Product Type**: Physical Product
**Name**: {product}
**Category**: [To be filled]

## Core Selling Points

1. **[Feature 1]**
   - Benefit: What does it do for the user?
   - Proof: How do we know it works?

2. **[Feature 2]**
   - Benefit: 
   - Proof: 

3. **[Feature 3]**
   - Benefit:
   - Proof:

## Target Audience

**Demographics**:
- Age range:
- Gender:
- Income level:
- Location:

**Psychographics**:
- Interests:
- Values:
- Lifestyle:

**Pain Points**:
1. [Pain point 1]
2. [Pain point 2]
3. [Pain point 3]

## Value Proposition

**Functional Benefits**: [What it does]
**Emotional Benefits**: [How it makes them feel]
**Social Benefits**: [How it improves their status/relationships]

## Messaging Strategy

**Headline Concepts**:
1. [Concept 1]
2. [Concept 2]
3. [Concept 3]

**Key Messages**:
1. [Message 1]
2. [Message 2]
3. [Message 3]

## Pricing & Offer Strategy

**Price Point**: 
**Positioning**: [Premium, Mid-range, Budget]
**Special Offers**: [Discounts, bundles, bonuses]

## Call to Action

**Primary CTA**: [What should they do?]
**Urgency Element**: [Limited time, limited quantity, etc.]
""",
        'service': f"""# Marketing Strategy: {product}

## Service Analysis

**Service Type**: [Consulting, Coaching, Software, etc.]
**Name**: {product}

## Core Offering

**Main Service**: [What do you do?]
**Delivery Method**: [How is it delivered?]
**Duration**: [How long does it take?]

## Transformation

**Before**: What does the client's life/business look like before?
**After**: What does it look like after working with you?
**Bridge**: How do you get them from Before to After?

## Target Client

**Ideal Client Profile**:
- Industry:
- Company size:
- Role:
- Pain points:
- Budget:

## Value Proposition

**Tangible Results**: [Measurable outcomes]
**Intangible Benefits**: [Confidence, peace of mind, etc.]
**ROI**: [Return on investment]

## Credibility Markers

**Case Studies**: [Specific client results]
**Testimonials**: [Client quotes]
**Credentials**: [Certifications, experience]

## Messaging Strategy

**Headline Concepts**:
1. [Concept 1]
2. [Concept 2]
3. [Concept 3]

**Key Messages**:
1. [Message 1]
2. [Message 2]
3. [Message 3]

## Offer Structure

**Service Tiers**: [Basic, Premium, VIP, etc.]
**Pricing**: [Price points]
**Bonuses**: [What's included?]

## Call to Action

**Primary CTA**: [Book a call, Sign up, etc.]
**Risk Reversal**: [Money-back guarantee, etc.]
"""
    }
    
    return templates.get(product_type, templates['product'])

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_strategist(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
