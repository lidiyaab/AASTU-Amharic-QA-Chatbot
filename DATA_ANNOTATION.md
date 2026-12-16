# Annotation guide
1. Extract nonempty survey fields by category; trim whitespace and remove exact duplicates. Keep raw responses private.
2. Screen for relevance, private information, and generated-looking text. Document uncertain authorship instead of labeling it human.
3. Assign an intent representing a single service request. Keep historical program-specific questions distinct.
4. Write Amharic and English answers based on documented university notices; use clarification/referral when unsupported. Add source URL, answer origin, review date, and status.
5. Status meanings: Source_supported = source supports answer; Historical_notice = dated notice, not current rule; Partial = some information verified; Clarification = insufficient question details; Referral_unverified = factual answer unverified.
6. AI-assisted paraphrases inherit source/status, are labeled synthetic and retain parent ID. Deduplicate by baseline-normalized question and intent.
7. Keep validation/test wording out of the searchable bank. Obtain further human review of labels and sources.
