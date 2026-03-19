#!/usr/bin/env python3
"""
Planner Agent - Designs copy structure and framework
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output

def run_planner(campaign_name, framework='Story', hook_type='story'):
    """Run Planner stage to design copy structure"""
    
    config = load_campaign_config(campaign_name)
    product = config['product']
    target_words = config['target_words']
    
    # Load strategy if available
    strategy = load_stage_output(campaign_name, 'strategy')
    
    print(f"📐 Planning structure for: {product}")
    print(f"   Framework: {framework}")
    print(f"   Hook type: {hook_type}")
    print(f"   Target words: {target_words}")
    
    # Generate structure
    structure_content = generate_structure(product, target_words, framework, hook_type, strategy)
    
    # Save output
    output_file = save_stage_output(campaign_name, 'structure', structure_content)
    
    print(f"\n✅ Structure saved to: {output_file}")
    print("\n" + "="*60)
    print(structure_content[:500] + "..." if len(structure_content) > 500 else structure_content)
    print("="*60)
    
    return structure_content

def generate_structure(product, target_words, framework, hook_type, strategy=None):
    """Generate copy structure based on framework"""
    
    frameworks = {
        'AIDA': generate_aida_structure,
        'PAS': generate_pas_structure,
        'Story': generate_story_structure,
        'Listicle': generate_listicle_structure
    }
    
    generator = frameworks.get(framework, generate_story_structure)
    return generator(product, target_words, hook_type)

def generate_aida_structure(product, target_words, hook_type):
    """Generate AIDA (Attention-Interest-Desire-Action) structure"""
    
    word_distribution = {
        'Attention': int(target_words * 0.20),
        'Interest': int(target_words * 0.30),
        'Desire': int(target_words * 0.35),
        'Action': int(target_words * 0.15)
    }
    
    hooks = {
        'story': 'Personal story opening that creates immediate connection',
        'scene': 'Vivid scene description that places reader in a relatable moment',
        'data': 'Surprising statistic or fact that challenges assumptions',
        'question': 'Rhetorical question that resonates with target pain point'
    }
    
    return f"""# Copy Structure: AIDA Framework

## Product: {product}
**Total Words**: {target_words}
**Framework**: AIDA (Attention → Interest → Desire → Action)

---

## Section 1: Attention (Hook) - {word_distribution['Attention']} words

**Hook Type**: {hook_type}
**Approach**: {hooks[hook_type]}

**Hook Candidates** (3 options to choose from):

### Hook A - Story:
"[Write a personal anecdote about a relatable struggle related to {product}]"

### Hook B - Scene:
"[Paint a vivid picture: time, place, physical sensations, emotional state]"

### Hook C - Data:
"[Start with a surprising statistic or fact that creates urgency]"

**Key Elements**:
- [ ] Immediate emotional connection
- [ ] Relatability to target audience
- [ ] Sets up the problem/solution narrative

---

## Section 2: Interest - {word_distribution['Interest']} words

**Purpose**: Deepen engagement by expanding on the problem

**Content Blocks**:
1. **Agitate the Pain** (40% of section)
   - Describe the problem in detail
   - Use specific examples and scenarios
   - Show consequences of inaction

2. **Common Solutions That Fail** (30% of section)
   - What have people tried before?
   - Why didn't it work?
   - Build credibility through honest assessment

3. **The Pattern** (30% of section)
   - What's the underlying issue?
   - Why is this problem so persistent?

**Key Elements**:
- [ ] Reader feels "this is about me"
- [ ] Problem is specific and vivid
- [ ] Builds anticipation for solution

---

## Section 3: Desire - {word_distribution['Desire']} words

**Purpose**: Present the solution and make it irresistible

**Content Blocks**:
1. **The Solution Introduction** (20% of section)
   - Introduce {product} naturally
   - Connect to the problem established earlier

2. **Key Benefits** (40% of section)
   - Benefit 1: [Functional benefit]
   - Benefit 2: [Emotional benefit]
   - Benefit 3: [Social/transformative benefit]

3. **Proof & Credibility** (25% of section)
   - Testimonials or case studies
   - Author/creator credentials
   - Data or results

4. **Objection Handling** (15% of section)
   - Address common concerns
   - Risk reversal (guarantee, etc.)

**Key Elements**:
- [ ] Solution feels like a natural fit
- [ ] Benefits are specific and tangible
- [ ] Credibility markers are prominent
- [ ] Objections are preemptively addressed

---

## Section 4: Action (CTA) - {word_distribution['Action']} words

**Purpose**: Compel immediate action

**Content Blocks**:
1. **Clear Call-to-Action** (40% of section)
   - Specific instruction: "Click here", "Buy now", etc.
   - What exactly will they get?

2. **Urgency/Scarcity** (30% of section)
   - Limited time offer
   - Limited quantity
   - Price increasing soon

3. **Final Benefit Reminder** (30% of section)
   - What will their life look like after taking action?
   - Emotional payoff

**Key Elements**:
- [ ] CTA is unmissable and specific
- [ ] Urgency feels real, not manufactured
- [ ] Reinforces transformation

---

## Transition Points

**Hook → Interest**: "But here's the thing..."
**Interest → Desire**: "What if I told you..."
**Desire → Action**: "Here's how to get started..."

## Overall Checklist

- [ ] Opening grabs attention in 3 seconds
- [ ] Problem is deeply understood and articulated
- [ ] Solution appears at the right moment (not too early)
- [ ] Every claim is supported by proof
- [ ] CTA is clear and compelling
- [ ] Reading feels like a conversation, not a pitch
"""

def generate_pas_structure(product, target_words, hook_type):
    """Generate PAS (Problem-Agitate-Solve) structure"""
    
    word_distribution = {
        'Problem': int(target_words * 0.25),
        'Agitate': int(target_words * 0.35),
        'Solve': int(target_words * 0.40)
    }
    
    return f"""# Copy Structure: PAS Framework

## Product: {product}
**Total Words**: {target_words}
**Framework**: PAS (Problem → Agitate → Solve)

---

## Section 1: Problem - {word_distribution['Problem']} words

**Purpose**: Identify and articulate the core problem

**Content**:
- Open with relatable scenario
- Define the problem clearly
- Show you understand their situation

**Key Elements**:
- [ ] Problem is immediately recognizable
- [ ] Specific, not vague
- [ ] Emotional resonance

---

## Section 2: Agitate - {word_distribution['Agitate']} words

**Purpose**: Amplify the pain and consequences

**Content**:
- What happens if nothing changes?
- Emotional cost
- Opportunity cost
- Ripple effects on other areas of life

**Key Elements**:
- [ ] Pain is amplified but not exaggerated
- [ ] Consequences feel real
- [ ] Reader feels urgency without feeling manipulated

---

## Section 3: Solve - {word_distribution['Solve']} words

**Purpose**: Present {product} as the solution

**Content**:
- Introduce solution naturally
- How it works (simple explanation)
- Key benefits and outcomes
- Proof/testimonials
- Clear CTA with offer

**Key Elements**:
- [ ] Solution feels earned, not forced
- [ ] Mechanics are clear but not overwhelming
- [ ] Benefits are specific
- [ ] Risk is minimized

---

## Transition Points

**Problem → Agitate**: "And if that sounds familiar..."
**Agitate → Solve**: "But it doesn't have to be this way..."
"""

def generate_story_structure(product, target_words, hook_type):
    """Generate Story-driven structure"""
    
    word_distribution = {
        'Setup': int(target_words * 0.20),
        'Conflict': int(target_words * 0.30),
        'Climax': int(target_words * 0.25),
        'Resolution': int(target_words * 0.15),
        'CTA': int(target_words * 0.10)
    }
    
    return f"""# Copy Structure: Story Framework

## Product: {product}
**Total Words**: {target_words}
**Framework**: Story-Driven (Setup → Conflict → Climax → Resolution → CTA)

---

## Section 1: Setup - {word_distribution['Setup']} words

**Purpose**: Establish relatable protagonist and normal world

**Content**:
- Introduce main character (can be "I" or composite persona)
- Establish their life situation
- Show they're normal, relatable
- Hint at underlying dissatisfaction

**Key Elements**:
- [ ] Character is like the reader
- [ ] Situation feels authentic
- [ ] Small tension is introduced

---

## Section 2: Conflict - {word_distribution['Conflict']} words

**Purpose**: Problem erupts and escalates

**Content**:
- The inciting incident
- Attempts to solve it that fail
- Rising stakes and frustration
- Reaching breaking point

**Key Elements**:
- [ ] Conflict feels inevitable
- [ ] Failed attempts build empathy
- [ ] Breaking point is emotionally resonant

---

## Section 3: Climax - {word_distribution['Climax']} words

**Purpose**: Discovery of {product} and transformation

**Content**:
- How they discovered the solution
- What made them try it
- The transformation process
- Results and new reality

**Key Elements**:
- [ ] Discovery feels organic
- [ ] Skepticism is acknowledged
- [ ] Transformation is specific
- [ ] Results are tangible

---

## Section 4: Resolution - {word_distribution['Resolution']} words

**Purpose**: New normal and broader implications

**Content**:
- Life after transformation
- Reflection on what changed
- Why this matters beyond just them
- Introduction to CTA

**Key Elements**:
- [ ] New normal is aspirational
- [ ] Reflection adds depth
- [ ] Reader can see themselves in this future

---

## Section 5: CTA - {word_distribution['CTA']} words

**Purpose**: Reader's turn to begin their story

**Content**:
- Bridge: "Your story could be next"
- Specific action to take
- What they'll get
- Urgency if applicable

**Key Elements**:
- [ ] Transition from story to action is smooth
- [ ] CTA feels like invitation, not demand
- [ ] Clear next step

---

## Story Arc Check

- [ ] Beginning: Reader feels "this could be me"
- [ ] Middle: Tension builds authentically
- [ ] End: Transformation feels possible
- [ ] Product is the mentor, not the hero
"""

def generate_listicle_structure(product, target_words, hook_type):
    """Generate Listicle structure"""
    
    list_items = 5 if target_words < 1500 else 7
    words_per_item = int((target_words - 300) / list_items)
    
    return f"""# Copy Structure: Listicle Framework

## Product: {product}
**Total Words**: {target_words}
**Framework**: Listicle ({list_items} items)

---

## Section 1: Hook - 200 words

**Purpose**: Promise value and establish relevance

**Headline Formula**: "X Ways [Product/Approach] Can [Desired Outcome]"

**Content**:
- Curiosity-driven headline
- Brief intro establishing credibility
- List preview/teaser

---

## List Items - {words_per_item} words each

**Item 1**: [Benefit/Point 1]
- Subheadline
- Explanation with example
- Connection to product

**Item 2**: [Benefit/Point 2]
- Subheadline
- Explanation with example
- Connection to product

**Item 3**: [Benefit/Point 3]
- Subheadline
- Explanation with example
- Connection to product

**Item 4**: [Benefit/Point 4]
- Subheadline
- Explanation with example
- Connection to product

**Item 5**: [Benefit/Point 5]
- Subheadline
- Explanation with example
- Connection to product

---

## Section 3: Wrap-up & CTA - 100 words

**Purpose**: Summarize value and drive action

**Content**:
- Quick recap of key takeaway
- Transition to offer
- Clear CTA

---

## Listicle Tips

- [ ] Each item delivers standalone value
- [ ] Items build in importance or flow logically
- [ ] Odd numbers work better than even
- [ ] First and last items are strongest
- [ ] Internal consistency in formatting
"""

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_planner(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'Story', sys.argv[3] if len(sys.argv) > 3 else 'story')
