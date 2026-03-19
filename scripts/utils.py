#!/usr/bin/env python3
"""
Utility functions for Marketing Writer
"""

import os
import json
from pathlib import Path
from datetime import datetime

def get_project_root():
    """Find project root by looking for .marketing-writer marker"""
    cwd = Path.cwd()
    while cwd != cwd.parent:
        if (cwd / '.marketing-writer').exists():
            return cwd
        cwd = cwd.parent
    raise RuntimeError("Not in a marketing-writer project. Run 'marketing-writer init <name>' first.")

def init_project(name):
    """Initialize a new marketing-writer project"""
    project_dir = Path(name)
    project_dir.mkdir(exist_ok=True)
    
    # Create marker file
    (project_dir / '.marketing-writer').touch()
    
    # Create directories
    (project_dir / 'campaigns').mkdir(exist_ok=True)
    (project_dir / 'templates').mkdir(exist_ok=True)
    
    print(f"✅ Initialized project: {name}")
    print(f"   Location: {project_dir.absolute()}")

def create_campaign(product, type_, platform, words):
    """Create a new campaign"""
    root = get_project_root()
    campaigns_dir = root / 'campaigns'
    
    # Generate campaign ID
    campaign_id = product.lower().replace(' ', '-').replace('《', '').replace('》', '')[:30]
    campaign_dir = campaigns_dir / campaign_id
    
    if campaign_dir.exists():
        print(f"⚠️ Campaign '{campaign_id}' already exists")
        return
    
    campaign_dir.mkdir(parents=True)
    (campaign_dir / 'drafts').mkdir()
    (campaign_dir / 'stages').mkdir()
    
    # Create campaign config
    config = {
        'id': campaign_id,
        'product': product,
        'type': type_,
        'platform': platform,
        'target_words': words,
        'created_at': datetime.now().isoformat(),
        'status': 'created'
    }
    
    with open(campaign_dir / 'config.json', 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Created campaign: {campaign_id}")
    print(f"   Product: {product}")
    print(f"   Platform: {platform}")
    print(f"   Target words: {words}")

def list_campaigns():
    """List all campaigns"""
    root = get_project_root()
    campaigns_dir = root / 'campaigns'
    
    if not campaigns_dir.exists():
        print("No campaigns found")
        return
    
    campaigns = []
    for campaign_dir in campaigns_dir.iterdir():
        if campaign_dir.is_dir():
            config_file = campaign_dir / 'config.json'
            if config_file.exists():
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    campaigns.append(config)
    
    if not campaigns:
        print("No campaigns found")
        return
    
    print(f"{'Campaign ID':<20} {'Product':<20} {'Platform':<10} {'Status':<10}")
    print("-" * 70)
    for c in campaigns:
        print(f"{c['id']:<20} {c['product']:<20} {c['platform']:<10} {c.get('status', 'unknown'):<10}")

def load_campaign_config(campaign_name):
    """Load campaign configuration"""
    root = get_project_root()
    config_path = root / 'campaigns' / campaign_name / 'config.json'
    
    if not config_path.exists():
        raise RuntimeError(f"Campaign '{campaign_name}' not found")
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_stage_output(campaign_name, stage_name, content):
    """Save stage output to file"""
    root = get_project_root()
    stage_file = root / 'campaigns' / campaign_name / 'stages' / f'{stage_name}.md'
    
    with open(stage_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return stage_file

def load_stage_output(campaign_name, stage_name):
    """Load stage output from file"""
    root = get_project_root()
    stage_file = root / 'campaigns' / campaign_name / 'stages' / f'{stage_name}.md'
    
    if not stage_file.exists():
        return None
    
    with open(stage_file, 'r', encoding='utf-8') as f:
        return f.read()

def export_copy(campaign_name, format='md'):
    """Export final copy"""
    root = get_project_root()
    campaign_dir = root / 'campaigns' / campaign_name
    
    # Load final content
    edited_content = load_stage_output(campaign_name, 'edited')
    if not edited_content:
        print("❌ No edited content found. Run pipeline first.")
        return
    
    # Export based on format
    if format == 'md':
        output_file = campaign_dir / f'{campaign_name}.md'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(edited_content)
    elif format == 'txt':
        output_file = campaign_dir / f'{campaign_name}.txt'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(edited_content)
    elif format == 'html':
        output_file = campaign_dir / f'{campaign_name}.html'
        # Simple markdown to HTML conversion
        html_content = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{campaign_name}</title>
</head>
<body>
<pre>{edited_content}</pre>
</body>
</html>"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    print(f"✅ Exported to: {output_file}")
