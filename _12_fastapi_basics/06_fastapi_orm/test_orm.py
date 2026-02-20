"""
SQLModel ORM 작업 예제 코드
FastAPI 없이 순수 SQLModel ORM만을 사용한 데이터베이스 작업 예제
"""

from enum import Enum
from sqlmodel import Field, SQLModel, Session, create_engine, select
from typing import List, Optional


# 모델 정의
class Gender(str, Enum):
    """성별 열거형"""
    MALE = "male"
    FEMALE = "female"


class Hero(SQLModel, table=True):
    """Hero 모델"""
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    age: Optional[int] = Field(default=None, index=True)
    secret_name: str
    gender: Optional[Gender] = Field(default=None, index=True)


# 데이터베이스 설정
sqlite_file_name = "heroes.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, echo=True)  # echo=True로 SQL 쿼리 출력


def create_tables():
    """테이블 생성"""
    SQLModel.metadata.create_all(engine)
    print("✅ 테이블이 생성되었습니다.")


def insert_sample_data():
    """샘플 데이터 삽입"""
    with Session(engine) as session:
        # 기존 데이터 확인
        existing_hero = session.exec(select(Hero)).first()
        if existing_hero:
            print("⚠️ 이미 데이터가 존재합니다.")
            return
        
        # 샘플 히어로들 생성
        heroes = [
            Hero(name="Spider-Man", secret_name="Peter Parker", age=25, gender=Gender.MALE),
            Hero(name="Iron Man", secret_name="Tony Stark", age=45, gender=Gender.MALE),
            Hero(name="Wonder Woman", secret_name="Diana Prince", age=30, gender=Gender.FEMALE),
            Hero(name="Black Widow", secret_name="Natasha Romanoff", age=35, gender=Gender.FEMALE),
            Hero(name="Captain America", secret_name="Steve Rogers", age=100, gender=Gender.MALE),
        ]
        
        for hero in heroes:
            session.add(hero)
        
        session.commit()
        print(f"✅ {len(heroes)}명의 히어로 데이터가 추가되었습니다.")


def create_hero(name: str, secret_name: str, age: Optional[int] = None, gender: Optional[Gender] = None) -> Hero:
    """새 히어로 생성"""
    with Session(engine) as session:
        hero = Hero(name=name, secret_name=secret_name, age=age, gender=gender)
        session.add(hero)
        session.commit()
        session.refresh(hero) # 🔄 생성후 DB에서 최신 상태 가져오기(id, created_at등)
        print(f"✅ 히어로 '{hero.name}' (ID: {hero.id})가 생성되었습니다.")
        return hero


def get_all_heroes() -> List[Hero]:
    """모든 히어로 조회"""
    with Session(engine) as session:
        heroes = session.exec(select(Hero)).all()
        print(f"📋 총 {len(heroes)}명의 히어로가 조회되었습니다.")
        return heroes


def get_hero_by_id(hero_id: int) -> Optional[Hero]:
    """ID로 히어로 조회"""
    with Session(engine) as session:
        hero = session.get(Hero, hero_id)
        if hero:
            print(f"🔍 히어로 '{hero.name}' (ID: {hero_id})를 찾았습니다.")
        else:
            print(f"❌ ID {hero_id}인 히어로를 찾을 수 없습니다.")
        return hero


def get_heroes_by_gender(gender: Gender) -> List[Hero]:
    """성별로 히어로 조회"""
    with Session(engine) as session:
        heroes = session.exec(select(Hero).where(Hero.gender == gender)).all()
        print(f"👥 {gender.value} 성별의 히어로 {len(heroes)}명을 조회했습니다.")
        return heroes


def get_heroes_by_age_range(min_age: int, max_age: int) -> List[Hero]:
    """나이 범위로 히어로 조회"""
    with Session(engine) as session:
        heroes = session.exec(
            select(Hero).where(Hero.age >= min_age, Hero.age <= max_age)
        ).all()
        print(f"📊 나이 {min_age}-{max_age}세 히어로 {len(heroes)}명을 조회했습니다.")
        return heroes


def search_heroes_by_name(name_keyword: str) -> List[Hero]:
    """이름으로 히어로 검색"""
    with Session(engine) as session:
        heroes = session.exec(
            select(Hero).where(Hero.name.contains(name_keyword))
        ).all()
        print(f"🔎 '{name_keyword}' 포함된 이름의 히어로 {len(heroes)}명을 찾았습니다.")
        return heroes


def update_hero(hero_id: int, **kwargs) -> Optional[Hero]:
    """히어로 정보 업데이트"""
    with Session(engine) as session:
        hero = session.get(Hero, hero_id)
        if not hero:
            print(f"❌ ID {hero_id}인 히어로를 찾을 수 없습니다.")
            return None
        
        # 제공된 필드만 업데이트
        for field, value in kwargs.items():
            if hasattr(hero, field):
                setattr(hero, field, value)
        
        session.add(hero)
        session.commit()
        session.refresh(hero) # 🔄 생성후 DB에서 최신 상태 가져오기(변경컬럼값, modified_at 등)
        print(f"✏️ 히어로 '{hero.name}' (ID: {hero_id}) 정보가 업데이트되었습니다.")
        return hero


def delete_hero(hero_id: int) -> bool:
    """히어로 삭제"""
    with Session(engine) as session:
        hero = session.get(Hero, hero_id)
        if not hero:
            print(f"❌ ID {hero_id}인 히어로를 찾을 수 없습니다.")
            return False
        
        hero_name = hero.name
        session.delete(hero)
        session.commit()
        print(f"🗑️ 히어로 '{hero_name}' (ID: {hero_id})가 삭제되었습니다.")
        return True


def get_hero_statistics():
    """히어로 통계 정보"""
    with Session(engine) as session:
        total_count = session.exec(select(Hero)).all()
        male_count = session.exec(select(Hero).where(Hero.gender == Gender.MALE)).all()
        female_count = session.exec(select(Hero).where(Hero.gender == Gender.FEMALE)).all()
        
        print("📊 히어로 통계:")
        print(f"   전체: {len(total_count)}명")
        print(f"   남성: {len(male_count)}명")
        print(f"   여성: {len(female_count)}명")
        
        # 평균 나이 계산
        heroes_with_age = [h for h in total_count if h.age is not None]
        if heroes_with_age:
            avg_age = sum(h.age for h in heroes_with_age) / len(heroes_with_age)
            print(f"   평균 나이: {avg_age:.1f}세")


def demo_operations():
    """ORM 작업 데모"""
    print("🚀 SQLModel ORM 작업 데모 시작\n")
    
    # 1. 테이블 생성
    print("1️⃣ 테이블 생성")
    create_tables()
    print()
    
    # 2. 샘플 데이터 삽입
    print("2️⃣ 샘플 데이터 삽입")
    insert_sample_data()
    print()
    
    # 3. 모든 히어로 조회
    print("3️⃣ 모든 히어로 조회")
    all_heroes = get_all_heroes()
    for hero in all_heroes:
        print(f"   - {hero.name} ({hero.secret_name}), 나이: {hero.age}, 성별: {hero.gender}")
    print()
    
    # 4. ID로 히어로 조회
    print("4️⃣ ID로 히어로 조회")
    hero = get_hero_by_id(1)
    if hero:
        print(f"   - {hero.name}: {hero.secret_name}")
    print()
    
    # 5. 성별로 히어로 조회
    print("5️⃣ 성별로 히어로 조회")
    male_heroes = get_heroes_by_gender(Gender.MALE)
    print(f"   남성 히어로들: {[h.name for h in male_heroes]}")
    print()
    
    # 6. 나이 범위로 조회
    print("6️⃣ 나이 범위로 조회 (20-40세)")
    young_heroes = get_heroes_by_age_range(20, 40)
    print(f"   20-40세 히어로들: {[h.name for h in young_heroes]}")
    print()
    
    # 7. 이름으로 검색
    print("7️⃣ 이름으로 검색 ('Man' 포함)")
    man_heroes = search_heroes_by_name("Man")
    print(f"   'Man' 포함 히어로들: {[h.name for h in man_heroes]}")
    print()
    
    # 8. 새 히어로 생성
    print("8️⃣ 새 히어로 생성")
    new_hero = create_hero("Hulk", "Bruce Banner", 40, Gender.MALE)
    print()
    
    # 9. 히어로 정보 업데이트
    print("9️⃣ 히어로 정보 업데이트")
    if new_hero:
        update_hero(new_hero.id, age=42, name="The Hulk")
    print()
    
    # 10. 통계 정보
    print("🔟 통계 정보")
    get_hero_statistics()
    print()
    
    # 11. 히어로 삭제
    print("1️⃣1️⃣ 히어로 삭제")
    if new_hero:
        delete_hero(new_hero.id)
    print()
    
    print("✅ 데모 완료!")


if __name__ == "__main__":
    demo_operations()
