from fastapi import APIRouter, HTTPException
from app.models.order import CreateOrderRequest, OrderResponse
from app.services import order_service, s3_service


# Equivalent to @RestController + @RequestMapping("/orders") in Java
router = APIRouter(prefix="/orders", tags=["orders"])

# Equivalent to your Java:
# @PostMapping
# @Operation(summary = "Create a new order")
# public ResponseEntity<OrderResponse> create(@RequestBody CreateOrderRequest request)
@router.post(
    "",
    response_model=OrderResponse,
    status_code=201,
    summary="Create a new order",
)
def create_order(request: CreateOrderRequest) -> OrderResponse:
    order = order_service.create_order(
        customer_id=request.customer_id,
        total=request.total,
    )
    return OrderResponse.from_order(order)

# Equivalent to your Java:
# @GetMapping("/customer/{customerId}")
# @Operation(summary = "Get all orders for a customer")
# public ResponseEntity<List<OrderResponse>> getByCustomerId(@PathVariable String customerId)
@router.get(
    "/customer/{customer_id}",
    response_model=list[OrderResponse],
    summary="Get all orders for a customer",
)
def get_by_customer_id(customer_id: str) -> list[OrderResponse]:
    orders = order_service.get_by_customer_id(customer_id)
    s3_result = order_service.get_order_notes("test.txt")

    if not orders:
        raise HTTPException(status_code=404, detail=f"No orders found for customer {customer_id}")

    # Equivalent to .stream().map(OrderResponse::from).toList() in Java
    return [OrderResponse.from_order(order) for order in orders]
