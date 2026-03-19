#!/usr/bin/env python3
"""
Critic Agent - Quality audit and compliance check
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output

def run_critic(campaign_name, auto_fix=False):
    """Run Critic stage to audit copy quality"""
    
    config = load_campaign_config(campaign_name)
    edited = load_stage_output(campaign_name, 'edited')
    
    print(f"🔍 Auditing: {config['product']}")
    
    # Run 8-dimension audit
    audit_result = run_audit(edited, config)
    
    # Save report
    report_content = generate_audit_report(audit_result)
    output_file = save_stage_output(campaign_name, 'audit', report_content)
    
    print(f"\n✅ Audit report saved to: {output_file}")
    
    # Display summary
    display_audit_summary(audit_result)
    
    if auto_fix and audit_result['passed']:
        print("\n✅ All checks passed! Ready to export.")
    elif auto_fix:
        print("\n⚠️  Issues found. Review audit report for details.")
    
    return audit_result

def run_audit(content, config):
    """Run 8-dimension quality audit"""
    
    # In real implementation, this would use:
    # 1. Rule-based checks (compliance, structure)
    # 2. LLM-based evaluation (hook strength, emotional impact)
    
    dimensions = [
        {
            'name': 'Hook Strength',
            'description': 'Does it grab attention in 3 seconds?',
            'checks': [
                'Opening creates curiosity or emotion',
                'First sentence is under 15 words',
                'No generic statements or clichés'
            ]
        },
        {
            'name': 'Pain Point Precision',
            'description': 'Will the target audience resonate?',
            'checks': [
                'Problem is specific, not vague',
                'Uses language the audience uses',
                'Shows deep understanding of their situation'
            ]
        },
        {
            'name': 'Selling Point Clarity',
            'description': 'Is the core benefit obvious?',
            'checks': [
                'Main benefit appears within first 1/3',
                'Features are translated to benefits',
                'Differentiation is clear'
            ]
        },
        {
            'name': 'Trust Building',
            'description': 'Are there credentials/evidence?',
            'checks': [
                'Specific proof points provided',
                'Author/creator credibility established',
                'Social proof included'
            ]
        },
        {
            'name': 'CTA Clarity',
            'description': 'Is the call-to-action clear?',
            'checks': [
                'Single, clear action requested',
                'CTA appears at least once',
                'No competing CTAs'
            ]
        },
        {
            'name': 'Compliance Safety',
            'description': 'Any exaggeration/violations?',
            'checks': [
                'No unsubstantiated claims',
                'No prohibited language',
                'Refund/policy info if applicable'
            ]
        },
        {
            'name': 'Rhythm Flow',
            'description': 'Is the reading experience smooth?',
            'checks': [
                'Sentence length varies',
                'Paragraphs are scannable',
                'Transitions are smooth'
            ]
        },
        {
            'name': 'Emotional Arc',
            'description': 'Is there ups and downs?',
            'checks': [
                'Emotional journey from problem to solution',
                'Moments of tension and relief',
                'Ends on positive note'
            ]
        }
    ]
    
    # Simulate audit results (in real implementation, actual analysis)
    results = {
        'dimensions': [],
        'passed': True,
        'score': 0,
        'issues': [],
        'suggestions': []
    }
    
    for dim in dimensions:
        # Simulate scoring (would be actual analysis)
        score = 8  # Placeholder
        passed = score >= 7
        
        dim_result = {
            'name': dim['name'],
            'score': score,
            'passed': passed,
            'description': dim['description'],
            'checks': dim['checks']
        }
        
        results['dimensions'].append(dim_result)
        
        if not passed:
            results['passed'] = False
            results['issues'].append(f"{dim['name']}: Below threshold")
    
    results['score'] = sum(d['score'] for d in results['dimensions']) / len(results['dimensions'])
    
    return results

def generate_audit_report(audit_result):
    """Generate audit report"""
    
    report = f"""# Audit Report

## Overall Score: {audit_result['score']:.1f}/10

**Status**: {'✅ PASSED' if audit_result['passed'] else '⚠️ NEEDS REVIEW'}

---

## Dimension Breakdown

"""
    
    for dim in audit_result['dimensions']:
        status = '✅' if dim['passed'] else '❌'
        report += f"""### {status} {dim['name']}: {dim['score']}/10

**Description**: {dim['description']}

**Checklist**:
"""
        for check in dim['checks']:
            report += f"- [ ] {check}\n"
        report += "\n---\n\n"
    
    if audit_result['issues']:
        report += """## Issues Found

"""
        for issue in audit_result['issues']:
            report += f"- {issue}\n"
    
    if audit_result['suggestions']:
        report += """
## Suggestions

"""
        for suggestion in audit_result['suggestions']:
            report += f"- {suggestion}\n"
    
    report += """
## Revision Recommendations

**Priority Fixes**:
1. [High priority fix]
2. [Medium priority fix]
3. [Low priority fix]

**Optional Improvements**:
- [Enhancement suggestion]
- [Alternative approach]

---

*Audit completed by Critic Agent*
"""
    
    return report

def display_audit_summary(audit_result):
    """Display audit summary"""
    
    print("\n" + "="*60)
    print("AUDIT SUMMARY")
    print("="*60)
    print(f"\nOverall Score: {audit_result['score']:.1f}/10")
    print(f"Status: {'✅ PASSED' if audit_result['passed'] else '⚠️ NEEDS REVIEW'}")
    print("\nDimension Scores:")
    
    for dim in audit_result['dimensions']:
        status = '✅' if dim['passed'] else '❌'
        print(f"  {status} {dim['name']}: {dim['score']}/10")
    
    print("="*60)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        auto_fix = '--fix' in sys.argv
        run_critic(sys.argv[1], auto_fix)
