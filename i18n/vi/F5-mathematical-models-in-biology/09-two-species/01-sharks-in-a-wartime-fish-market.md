---
title: Cá mập ngoài chợ cá thời chiến
source: content/F5-mathematical-models-in-biology/09-two-species/01-sharks-in-a-wartime-fish-market.md
source_hash: "86a05746"
translator: agent:f5-ch09
reviewed_by: ""
---

Hãy hình dung chợ cá của một bến cảng bên biển Adriatic, khoảng năm 1920. Trên nền đá ướt có cá mòi, cá đối và cá tuyết, và nằm giữa chúng là cá mập và cá đuối. Thế chiến thứ nhất đã qua. Trong chiến tranh ít thuyền ra khơi, vì biển là chiến trường.

Umberto D'Ancona, một nhà động vật học sinh ở thành phố cảng Fiume, ngày nay là Rijeka, đã thu thập sổ sách của những khu chợ như thế. Ông tính xem phần nào của mẻ cá là selachian, tức nhóm cá mập và cá đuối [@lopezgomez2026]. Phần lớn chúng ăn các loài cá khác. Đây là một phần của bảng, tính bằng phần trăm của cả mẻ cá [@volterra1931].

| Năm | Trieste | Fiume |
| --- | --- | --- |
| 1912 | 9,5 | không có số |
| 1914 | 14,6 | 11,9 |
| 1915 | 7,6 | 21,4 |
| 1916 | 16,2 | 22,1 |
| 1917 | 15,4 | 21,2 |
| 1919 | 19,9 | 27,3 |
| 1921 | 13,3 | 15,9 |
| 1923 | 10,2 | 10,7 |

Ở cả hai cảng, phần của những kẻ săn mồi cao trong và ngay sau chiến tranh, rồi giảm khi thuyền trở lại. Có một con số làm hỏng bức tranh: Trieste năm 1915.

Vì sao sự yên ổn của biển lại giúp cá mập nhiều hơn giúp con mồi của chúng? Nếu thuyền bắt cả hai, thì lúc nghỉ phải giúp cả hai. D'Ancona đưa câu hỏi cho một nhà toán học, Vito Volterra. Năm 1926 Volterra trả lời bằng một cặp phương trình [@volterra1926]. Alfred Lotka đã viết ra đúng cặp đó năm 1920, cho một loài cây và một loài vật ăn cây [@lotka1920].

## Câu chuyện bằng ô và mũi tên

Volterra không bắt đầu với cả biển và mọi loài cá trong đó. Ông giữ lại hai loại: kẻ bị ăn và kẻ ăn. Nói theo Chương 1, Mô hình dùng để làm gì, đó là một [[model-assumption|giả định của mô hình]], điều mà mô hình coi là cho sẵn. Mọi con cá mập là một con số, và mọi con mồi của chúng là một con số khác.

Rồi ông kể một câu chuyện bằng bốn câu ngắn:

1. Con mồi tìm được đủ thức ăn, nên khi không có kẻ săn mồi, chúng sinh sôi với tốc độ đều tính trên mỗi con.
2. Kẻ săn mồi ăn con mồi khi gặp chúng.
3. Kẻ săn mồi chỉ sống nhờ loại con mồi này. Không có nó, chúng chết dần với tốc độ đều tính trên mỗi con.
4. Những gì kẻ săn mồi ăn trở thành, một phần, kẻ săn mồi mới.

@fig:f5-09-boxes vẽ bốn câu này.

::: figure fig:f5-09-boxes {fig=f5-09-boxes width=0.95 alt="Hai ô, con mồi x và kẻ săn mồi y. Mũi tên liền: sinh ra, a x, đi vào ô con mồi, và bị ăn, b x y, đi ra khỏi ô đó; sinh ra, d x y, đi vào ô kẻ săn mồi, và chết đi, c y, đi ra. Một mũi tên đứt nét có dấu trừ chạy từ kẻ săn mồi tới con mồi, một mũi tên có dấu cộng chạy từ con mồi tới kẻ săn mồi."}
Câu chuyện dưới dạng ô và mũi tên. Mũi tên liền là dòng con vật đi vào hoặc đi ra khỏi một ô. Mũi tên đứt nét là một ảnh hưởng, kèm dấu của nó.
:::

Hãy đi một vòng theo các mũi tên đứt nét. Nhiều con mồi hơn thì nhiều kẻ săn mồi hơn (dấu cộng). Nhiều kẻ săn mồi hơn thì ít con mồi hơn (dấu trừ). Một vòng có một dấu cộng và một dấu trừ thì đẩy ngược lại: cái gì đi lên về sau cũng bị kéo xuống. Nhưng cái kéo ấy đến muộn, vì kẻ săn mồi cần thời gian để sinh ra và thời gian để chết đi. Chương 8, Nhịp điệu, cho thấy ở những hệ khác rằng một cái kéo đến muộn có thể gây ra dao động.

## Chúng gặp nhau thường đến đâu?

Câu thứ hai cần một con số. Mỗi năm có bao nhiêu con mồi bị ăn? Hãy nghĩ đến một cánh đồng có 10 con thỏ và 1 con linh miêu đi lang thang không theo kế hoạch nào. Bây giờ đặt 20 con thỏ lên cùng cánh đồng đó. Con linh miêu gặp thỏ thường gấp đôi. Nếu lại đặt 2 con linh miêu ở đó, số lần gặp cũng gấp đôi lần nữa.

| Thỏ trên đồng | Linh miêu trên đồng | Số lần gặp, lấy 1 linh miêu và 10 thỏ làm đơn vị |
| --- | --- | --- |
| 10 | 1 | 1 |
| 20 | 1 | 2 |
| 20 | 2 | 4 |
| 30 | 3 | 9 |

Vậy số lần gặp tăng theo tích của hai con số. Volterra gọi đây là phương pháp gặp gỡ [@ginoux2018]. Nó được mượn từ hoá học, nơi tốc độ của một phản ứng đi theo tích của hai lượng chất. Nó đúng với những vật chuyển động mù quáng và được trộn đều. Thỏ biết trốn và linh miêu biết rình bên lối mòn thì không như thế, nên đây là giả định cần nghi ngờ trước tiên. @sec:a-hunter-that-gets-full trở lại với nó.

::: check chk:f5-09-count-meetings
Số thỏ gấp ba lần năm ngoái và số linh miêu còn một nửa. Số lần gặp thay đổi theo hệ số nào, nếu phương pháp gặp gỡ đúng?
:::

::: check chk:f5-09-share-or-number
Phần của cá mập ngoài chợ tăng từ 10 lên 20 phần trăm. Hãy nêu hai thay đổi khác nhau ở ngoài biển mà cái nào cũng gây ra điều này.
:::
