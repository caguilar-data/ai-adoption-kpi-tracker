import pandas as pd

def calculate_adoption_kpis(data):
    """Calculates active adoption rates and readiness metrics across R&D units."""
    df = pd.DataFrame(data)
    df['adoption_rate_pct'] = round((df['active_ai_users'] / df['total_staff']) * 100, 1)
    df['status'] = df['adoption_rate_pct'].apply(
        lambda x: 'Target Met' if x >= 75.0 else 'Needs Enablement Coaching'
    )
    return df

if __name__ == "__main__":
    # Simulated R&D / PPM unit data
    sample_data = {
        'business_unit': ['Development Asset Leads (DAL)', 'Program Management', 'mRNA Process Dev', 'Clinical Ops'],
        'total_staff':[40, 60, 75, 80],
        'active_ai_users': [34, 48, 55, 62]
    }
    
    report = calculate_adoption_kpis(sample_data)
    print("=== AI & PPM Platform Adoption Summary ===")
    print(report.to_string(index=False))
