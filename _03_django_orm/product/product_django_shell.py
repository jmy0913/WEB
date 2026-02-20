from product.models import Product, Category, Discount, Review
from django.db.models import Sum, Avg, Count, Max, Min
from datetime import datetime, timedelta

### 1:N Product-Review ###
# 1. 특정 제품(Product)의 모든 리뷰 가져오기
reviews = Review.objects.filter(product_id=1)
for review in reviews:
    print(review.id, review.product, review.user_id, review.rating, review.comment)

product = Product.objects.get(id=1)
Review.objects.filter(product=product)

product.reviews # <django.db.models.fields.related_descriptors.create_reverse_many_to_one_manager.<locals>.RelatedManager object at 0x0000024A37C019D0>
product.reviews.all()

# 2. 특정 제품(Product)의 평균 평점과 리뷰 개수 가져오기
product = Product.objects.get(id=1)
average_rating = product.reviews.aggregate(avg_rating=Avg('rating'))['avg_rating'] # 4.0
review_count = product.reviews.count() # 4

# 3. 평점이 높은 리뷰(예: 4점 이상)만 가져오기
high_rating_reviews = product.reviews.filter(rating__gte=4)
for review in high_rating_reviews:
    print(f"[High Rating] User ID: {review.user_id}, Rating: {review.rating}, Comment: {review.comment}")

# 4. 모든 제품의 평균 평점과 리뷰 개수 가져오기
products_with_review_data = Product.objects.annotate(
    avg_rating=Avg('reviews__rating'),
    review_count=Count('reviews')
)
for product in products_with_review_data:
    avg_rating = f"{product.avg_rating:.2f}" if product.avg_rating else "0"
    print(f"Product: {product.name}, Average Rating: {avg_rating}, Reviews: {product.review_count}")

# 5. 특정 기간 동안 작성된 리뷰 가져오기
start_date = datetime.now() - timedelta(weeks=1) # seconds, microseconds, milliseconds, minutes, hours, weeks
end_date = datetime.now()
reviews = Review.objects.filter(created_at__range=(start_date, end_date))
for review in reviews:
    print(review.id, review.product, review.user_id, review.rating, review.comment)


### 1:1 Product-Discount ###
# 1. 특정 제품(Product)의 할인 정보 가져오기
product_id = 3
# discount가 존재하지 않는 product의 경우 Discount.DoesNotExist 예외 발생
try:
    discount = Discount.objects.get(product_id=product_id)
    print(f"Product: {discount.product.name}, Discount: {discount.discount_percentage}%, Start: {discount.start_date}, End: {discount.end_date}")
except Discount.DoesNotExist:
    print(f"Product with ID {product_id} has no discount information.")

# 2. 할인 중인 모든 제품 가져오기
current_date = datetime.now()
current_discounts = Discount.objects.filter(start_date__lte=current_date, end_date__gte=current_date)

for discount in current_discounts:
    print(f"Product: {discount.product.name}, Discount: {discount.discount_percentage}%, Ends on: {discount.end_date}")

# 3. 특정 할인율 이상인 제품 가져오기 (예: 20% 이상)
high_discounts = Discount.objects.filter(discount_percentage__gte=20)

for discount in high_discounts:
    print(f"[High Discount] Product: {discount.product.name}, Discount: {discount.discount_percentage}%")

# 4. 할인 정보와 함께 모든 제품 가져오기
# - prefetch_related를 통해 지연쿼리를 제한하고, 한번의 추가쿼리로 데이터를 미리 가져와 N+1 문제 해결한다.
products = Product.objects.all()
products_with_discounts = Product.objects.prefetch_related('discount')

for product in products_with_discounts:
    if hasattr(product, 'discount'):
        print(f"Product: {product.name}, Discount: {product.discount.discount_percentage}%, Ends: {product.discount.end_date}")
    else:
        print(f"Product: {product.name}, No discount available")

# 5. 할인 기간이 지난 제품 가져오기
expired_discounts = Discount.objects.filter(end_date__lt=current_date)

for discount in expired_discounts:
    print(f"[Expired Discount] Product: {discount.product.name}, Discount: {discount.discount_percentage}% (Ended on: {discount.end_date})")


### N:M Product-Category ###

# 1. 특정 제품(Product)이 속한 모든 카테고리 가져오기
product_id = 9  # 예시: 특정 Product ID
product = Product.objects.get(id=product_id)
categories = product.categories.all()

print(f"Product: {product.name} is in the following categories:")
for category in categories:
    print(f"- {category.name}")

# 2. 특정 카테고리(Category)에 속한 모든 제품 가져오기
category_name = "가전"  # 예시: 특정 Category 이름
try:
    category = Category.objects.get(name=category_name)
    products = category.products.all()

    print(f"Category: {category.name} contains the following products:")
    for product in products:
        print(f"- {product.name} (Price: {product.price}, Stock: {product.stock})")
except Category.DoesNotExist:
    print(f"Category '{category_name}' does not exist.")

# 3. 카테고리가 없는 제품(Product) 가져오기
products_without_category = Product.objects.filter(categories__isnull=True)

print("Products without a category:")
for product in products_without_category:
    print(f"- {product.name} (Price: {product.price}, Stock: {product.stock})")

# 4. 특정 제품(Product)에 새 카테고리 추가하기
new_category_name = "Seasonal"
new_category, created = Category.objects.get_or_create(name=new_category_name)
product.categories.add(new_category)

print(f"Added category '{new_category.name}' to product '{product.name}'.")

# 5. 모든 카테고리와 각 카테고리의 제품 수 출력하기
categories_with_product_count = Category.objects.annotate(product_count=Count('products'))

for category in categories_with_product_count:
    print(f"Category: {category.name}, Number of Products: {category.product_count}")

# 6. 여러 카테고리에 속한 제품(Product) 가져오기
multi_category_products = Product.objects.annotate(category_count=Count('categories')).filter(category_count__gt=1)

print("Products in multiple categories:")
for product in multi_category_products:
    print(f"- {product.name} (Categories: {product.categories.count()})")

### 집계 처리 ###
# 1.aggregate: 모든 객체에 대한 집계 처리
Product.objects.aggregate(total_count=Count('id')) # {'total_count': 5}
Product.objects.aggregate(total_price=Sum('price')) # {'total_price': 422000}
Product.objects.aggregate(avg_price=Avg('price')) # {'avg_price': 84400.0}
Product.objects.aggregate(max_price=Max('price')) # {'max_price': 230000}
Product.objects.aggregate(min_price=Min('price')) # {'min_price': 17000}

# 2.filter + aggregate: 특정 객체에 대한 집계 처리
Product.objects.filter(categories__name='가전') # <QuerySet [<Product: LG 올레드 TV 55인치>, <Product: Dyson V12 무선청소기>, <Product: Samsung Bespoke 냉장고>]>
Product.objects.filter(categories__name='가전').aggregate(avg_price=Avg('price')) # {'avg_price': 1893000.0}

# 3. 연관관계 annotate: 모든 객체에 대한 집계 처리 후 결과를 객체에 추가
# 외래 키 관계를 따라가며 데이터를 집계
# 상품별 리뷰 개수 (select product.name, count(*) from review group by product_id)
Review.objects.values('product').annotate(review_counts=Count('id'))
# <QuerySet [{'product': 1, 'review_counts': 4}, {'product': 2, 'review_counts': 2}, {'product': 3, 'review_counts': 1}, {'product': 4, 'review_cou nts': 2}, {'product': 5, 'review_counts': 3}, {'product': 6, 'review_counts': 1}, {'product': 7, 'review_counts': 2}, {'product': 9, 'review_counts': 1}, {'product': 10, 'review_counts': 2}]>
# 역방향 조회 가능하다.
Product.objects.values('id').annotate(review_counts=Count('reviews'))
# <QuerySet [{'id': 1, 'review_counts': 4}, {'id': 2, 'review_counts': 2}, {'id': 3, 'review_counts': 1}, {'id': 4, 'review_counts': 2}, {'id': 5, 'review_counts': 3}, {'id': 6, 'review_counts': 1}, {'id': 7, 'review_counts': 2}, {'id': 8, 'review_counts': 0}, {'id': 9, 'review_counts': 1}, {'id': 10, 'review_counts': 2}]>
# 이때, values는 생략할수 있고, annotate의 집계처리된 필드만 추가된다.
products = Product.objects.annotate(review_counts=Count('reviews'))
products_with_review_counts = [(product.name, product.review_counts) for product in products]
# [('iPhone 15 Pro', 4), ('Galaxy Z Flip5', 2), ('LG 올레드 TV 55인치', 1), ('Dyson V12 무선청소기', 2), ('Nintendo Switch OLED 모델', 3), ('MacBook Air 15인치 M2', 1), ('Sony WH-1000XM5', 2), ('Canon EOS R6 Mark II', 0), ('Apple Watch Series 9', 1), ('Samsung Bespoke 냉장고', 2)]

# 카테고리별 상품개수
Category.objects.values('name').annotate(product_count=Count('products'))
# <QuerySet [{'name': '가구/인테리어', 'product_count': 3}, {'name': '가전', 'product_count': 3}, {'name': '스마트폰/태블릿', 'product_count': 4}, {'name': '스포츠/레저', 'product_count': 2}, {'name': '패션/액세서리', 'product_count': 2}, {'name': '패션/의류', 'product_count': 0}]>
Product.objects.values('categories').annotate(product_count=Count('id'))
# <QuerySet [{'categories': 2, 'product_count': 4}, {'categories': 1, 'product_count': 3}, {'categories': 3, 'product_count': 3}, {'categories': 5, 'product_count': 2}, {'categories': 6, 'product_count': 2}, {'categories': None, 'product_count': 1}]>
# values 없이, annotate만 사용해도, 연관관계를 따라가며 집계처리된다.
categories = Category.objects.annotate(product_count=Count('products'), avg_product_price=Avg('products__price'))
categories_with_info = [(cate.name, cate.product_count, cate.avg_product_price) for cate in categories]
# [('가전', 3, 1893000.0), ('스마트폰/태블릿', 4, 1332250.0), ('가구/인테리어', 3, 1893000.0), ('패션/의류', 0, None), ('스포츠/레저', 2, 509000.0), ('패션/액세서리', 2, 549000.0)]


### @실습문제 - 연관관계 ###

from product.models import Product, Review, Discount, Category
from datetime import datetime, timedelta
from django.db.models import Count, Avg

# 1. 특정 제품의 이름에 "Phone"이 포함된 제품들을 조회

# 2. 특정 카테고리 이름이 "가전"인 카테고리에 속한 모든 제품을 조회

# 3. 리뷰가 없는 제품들을 조회

# 4. 평점이 4 이상인 리뷰가 달린 제품을 조회

# 5. 특정 할인율(예: 10%)보다 높은 할인을 적용받는 제품을 조회

# 6. 특정 날짜 (2025/02/01) 이후에 시작된 할인 정보를 가진 제품들을 조회

# 7. "패션"이라는 이름이 포함된 카테고리에 속한 모든 제품을 조회

# 8. 3개 이상의 카테고리에 속한 제품을 조회

# 9. 재고가 10이하인 제품들을 조회

# 10. "최상"라는 단어가 설명(description)에 포함된 제품들을 조회

# 11. 이번달에 작성된 리뷰 조회

# 12. 현재 할인중인 제품을 조회

# 13. 리뷰 수가 3개 이상인 제품들을 조회

# 14. 특정 사용자(user_id = 2)가 작성한 모든 리뷰를 조회

# 15. 평균 평점이 4.5 이상인 제품들을 조회

# 16. 특정 카테고리(가전)의 제품들 중 가격이 100,000원 이상인 제품을 조회

# 17. 20% 이상의 할인율을 적용받는 모든 제품을 조회

# 18. 가격이 50,000원 이상이고 재고가 10개 이상인 제품을 조회

# 19. 5점 만점 리뷰가 하나라도 달린 제품을 조회

# 20. 가장 최근 리뷰가 작성된 제품을 조회


# 1. 특정 제품의 이름에 "Phone"이 포함된 제품들을 조회
products_with_phone = Product.objects.filter(name__icontains="Phone")

# 2. 특정 카테고리 이름이 "가전"인 카테고리에 속한 모든 제품을 조회
electronics_products = Product.objects.filter(categories__name="가젼")

# 3. 리뷰가 없는 제품들을 조회
products_without_reviews = Product.objects.filter(reviews__isnull=True)

# 4. 평점이 4 이상인 리뷰가 달린 제품을 조회
products_with_high_reviews = Product.objects.filter(reviews__rating__gte=4).distinct()

# 5. 특정 할인율(예: 10%)보다 높은 할인을 적용받는 제품을 조회
high_discount_products = Product.objects.filter(discount__discount_percentage__gt=10)

# 6. 특정 날짜 (2025/02/01) 이후에 시작된 할인 정보를 가진 제품들을 조회
future_discounts = Product.objects.filter(discount__start_date__gte=datetime(2025, 2, 1))

# 7. "패션"이라는 이름이 포함된 카테고리에 속한 모든 제품을 조회
home_products = Product.objects.filter(categories__name__icontains="패션")

# 8. 3개 이상의 카테고리에 속한 제품을 조회
multi_category_products = Product.objects.annotate(category_count=Count('categories')).filter(category_count__gte=3)

# 9. 재고가 10이하인 제품들을 조회
out_of_stock_products = Product.objects.filter(stock__lte=10)

# 10. "최상"라는 단어가 설명(description)에 포함된 제품들을 조회
high_end_products = Product.objects.filter(description__icontains="최상")

# 11. 이번달에 작성된 리뷰 조회
import calendar
today = datetime.now()
start_of_month = today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
_, last_day = calendar.monthrange(today.year, today.month)
end_of_month = today.replace(day=last_day, hour=23, minute=59, second=59, microsecond=999999)

current_month_reviews = Review.objects.filter(created_at__range=(start_of_month, end_of_month))

# 12. 현재 할인중인 제품을 조회
# - 할인 시작 날짜와 종료 날짜 사이에 현재 날짜가 포함된 제품 조회
current_discounts = Product.objects.filter(discount__start_date__lte=datetime.now(), discount__end_date__gte=datetime.now())

# 13. 리뷰 수가 3개 이상인 제품들을 조회
products_with_many_reviews = Product.objects.annotate(review_count=Count('reviews')).filter(review_count__gte=3)

# 14. 특정 사용자(user_id = 2)가 작성한 모든 리뷰를 조회
user_reviews = Review.objects.filter(user_id=2)

# 15. 평균 평점이 4.5 이상인 제품들을 조회
high_average_rating_products = Product.objects.annotate(avg_rating=Avg('reviews__rating')).filter(avg_rating__gte=4.5)

# 16. 특정 카테고리(가전)의 제품들 중 가격이 100,000원 이상인 제품을 조회
expensive_category_products = Product.objects.filter(categories__name="가전", price__gte=100000)

# 17. 20% 이상의 할인율을 적용받는 모든 제품을 조회
products_with_high_discounts = Product.objects.filter(discount__discount_percentage__gte=20)

# 18. 가격이 50,000원 이상이고 재고가 10개 이상인 제품을 조회
pricey_in_stock_products = Product.objects.filter(price__gte=50000, stock__gte=10)

# 19. 5점 만점 리뷰가 하나라도 달린 제품을 조회
perfect_rating_products = Product.objects.filter(reviews__rating=5).distinct()

# 20. 가장 최근 리뷰가 작성된 제품을 조회
latest_review_date = Review.objects.aggregate(latest_date=Max('created_at'))['latest_date']
latest_reviewed_products = Product.objects.filter(reviews__created_at=latest_review_date).distinct()

for product in latest_reviewed_products:
    print(f"Product: {product.name}, Latest Review Date: {latest_review_date}")


