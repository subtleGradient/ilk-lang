theorem lem_proof : lem := fun p => by
  by_cases h : p
  · exact Or.inl h
  · exact Or.inr h
