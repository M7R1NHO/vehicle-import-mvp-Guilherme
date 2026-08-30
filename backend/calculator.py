from .models import Vehicle, ImportCosts


def calculate_import(vehicle: Vehicle, costs: ImportCosts):

    subtotal = (
        vehicle.purchase_price
        + costs.auction_country_fee
        + costs.auction_fee
        + costs.paper_invoice
        + costs.document_copy
    )

    total_car = (
        subtotal
        + costs.transport
        + costs.optimum_service
    )

    total_without_vat = (
        total_car
        + costs.reduced_certificate
        + costs.itv
        + costs.registration_tax
        + costs.agency
        + costs.registration
        + costs.college_registration_fee
        + costs.ivtm_management
        + costs.courier_service
        + costs.registration_tax_exemption
        + costs.traffic_registration_fee
        + costs.ivtm
        + costs.washing
    )

    total_with_supported_vat = (
        total_without_vat
        + costs.supported_vat
    )

    output_vat = costs.sale_price_without_vat * 0.21

    customer_total = (
        costs.sale_price_without_vat
        + output_vat
        + costs.customer_warranty
    )

    final_profit = (
        costs.sale_price_without_vat
        + costs.customer_warranty
        - total_without_vat
        - costs.warranty_cost
    )

    real_cost_with_vat = (
        total_without_vat
        + output_vat
    )

    result_with_vat = (
        customer_total
        - real_cost_with_vat
    )

    return {
        "subtotal": round(subtotal, 2),
        "total_car": round(total_car, 2),
        "total_without_vat": round(total_without_vat, 2),
        "supported_vat": round(costs.supported_vat, 2),
        "total_with_supported_vat": round(total_with_supported_vat, 2),
        "sale_price_without_vat": round(costs.sale_price_without_vat, 2),
        "output_vat": round(output_vat, 2),
        "customer_total": round(customer_total, 2),
        "warranty_cost": round(costs.warranty_cost, 2),
        "final_profit": round(final_profit, 2),
        "real_cost_with_vat": round(real_cost_with_vat, 2),
        "result_with_vat": round(result_with_vat, 2)
    }