Feature: Amazon Add to Cart

  Scenario: Add a product to cart
    Given I am on the Amazon home page
    When I search for "portronics bubble 4.0 wireless keyboard"
    And I click on the first product
    And I add the product to cart
    Then I should see the item in the cart
