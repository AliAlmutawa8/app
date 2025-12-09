from app import create_app
from extensions import db
from models import User, Employee, CertificationTemplate

app = create_app()
with app.app_context():
    db.drop_all()
    db.create_all()

    hr = User(email="hr1@example.com", role="hr")
    hr.set_password("password123")
    
    emp1 = User(email="emp1@example.com", role="employee")
    emp1.set_password("password123")
    
    emp2 = User(email="alice.woods@company.com", role="employee")
    emp2.set_password("password123")
    
    emp3 = User(email="bob.stone@company.com", role="employee")
    emp3.set_password("password123")
    
    db.session.add_all([hr, emp1, emp2, emp3])

    alice = Employee(first_name="Alice", last_name="Woods", email="alice.woods@company.com")
    bob = Employee(first_name="Bob", last_name="Stone", email="bob.stone@company.com")
    carol = Employee(first_name="Carol", last_name="Martinez", email="carol.martinez@company.com")
    
    db.session.add_all([alice, bob, carol])

    first_aid = CertificationTemplate(
        name="First Aid & CPR",
        issuer="Red Cross",
        questions=[
            "What is your certification number?",
            "When did you complete the training?",
            "Where did you complete the training?",
            "What is the expiry date of your certification?"
        ]
    )

    forklift = CertificationTemplate(
        name="Forklift Operator License",
        issuer="OSHA",
        questions=[
            "What is your license number?",
            "What type of forklift are you certified for?",
            "Who was your training instructor?",
            "What is the maximum load capacity you are certified for?"
        ]
    )

    food_safety = CertificationTemplate(
        name="Food Safety Handler",
        issuer="Health Department",
        questions=[
            "What is your certification number?",
            "When did you complete the course?",
            "What score did you achieve on the exam?",
            "List three key food safety practices you learned"
        ]
    )

    db.session.add_all([first_aid, forklift, food_safety])
    
    db.session.commit()
    
    print("✅ Database seeded successfully!")
    print("🔑 Login credentials:")
    print("   HR: hr1@example.com / password123")
    print("   Employee: emp1@example.com / password123")
    print("   Employee: alice.woods@company.com / password123")
    print("   Employee: bob.stone@company.com / password123")