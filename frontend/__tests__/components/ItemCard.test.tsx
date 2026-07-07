import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import ItemCard from "@/components/ItemCard";
import * as api from "@/lib/api";

const mockItem = {
  id: "abc-123",
  name: "Test Item",
  description: "A test description",
  created_at: "2024-01-01T00:00:00Z",
  updated_at: "2024-01-01T00:00:00Z",
};

describe("ItemCard", () => {
  it("renders item name and description", () => {
    render(<ItemCard item={mockItem} onDeleted={jest.fn()} />);
    expect(screen.getByText("Test Item")).toBeInTheDocument();
    expect(screen.getByText("A test description")).toBeInTheDocument();
  });

  it("calls onDeleted after successful delete", async () => {
    const onDeleted = jest.fn();
    jest.spyOn(api.itemsApi, "delete").mockResolvedValueOnce(undefined);
    jest.spyOn(window, "confirm").mockReturnValueOnce(true);

    render(<ItemCard item={mockItem} onDeleted={onDeleted} />);
    fireEvent.click(screen.getByRole("button", { name: /delete/i }));

    await waitFor(() => expect(onDeleted).toHaveBeenCalledWith("abc-123"));
  });

  it("does not delete if confirm is cancelled", () => {
    const onDeleted = jest.fn();
    jest.spyOn(window, "confirm").mockReturnValueOnce(false);

    render(<ItemCard item={mockItem} onDeleted={onDeleted} />);
    fireEvent.click(screen.getByRole("button", { name: /delete/i }));

    expect(onDeleted).not.toHaveBeenCalled();
  });
});
