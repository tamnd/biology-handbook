---
title: Tóm tắt
source: content/G1-genetics/03-chance-and-evidence/summary.md
source_hash: de7f7342
translator: agent:g1-c1-03
reviewed_by: ""
---

::: figure fig:g1-03-summary {fig=g1-03-summary width=0.95 alt="Hai khung về một ý tưởng của chương này. Khung trái, đề một số đếm không bao giờ chính xác, cho thấy một cột ngắn cho một lớp đã đếm nằm hơi trên một đường nét đứt đánh dấu kì vọng, với một mũi tên hai đầu giữa chúng dán nhãn rung lắc cơ hội. Khung phải, đề biến khoảng chênh thành một con số, cho thấy công thức chi bình phương tổng của O trừ E bình phương chia cho E dẫn một mũi tên vào một đường cong chi bình phương; một đường đứng cắt đuôi ở giá trị tới hạn, và một dấu tích bên dưới đường ghi hợp, một dấu chéo bên trên nó ghi bác bỏ. Một dòng chữ bên dưới cả hai khung ghi: một số đếm hợp với một tỉ lệ khi chi bình phương của nó ở dưới giá trị tới hạn cho bậc tự do của nó."}
:::

Một lí thuyết tiên đoán một tỉ lệ, nhưng một số đếm thực không bao giờ nằm đúng trên nó. Cơ hội dịch mỗi số đếm. Toàn bộ công việc của chương này là quyết định khi nào một khoảng chênh giữa một số đếm và một tỉ lệ là sự rung lắc thông thường, và khi nào nó quá lớn để đổ cho cơ hội (@sec:when-does-a-count-fit).

Hai quy tắc của cơ hội dựng nên xác suất mà một phép lai cần (@def:product-rule, @def:sum-rule). [Quy tắc nhân]{.idx} nhân các cơ hội của những biến cố độc lập phải cùng xảy ra; [quy tắc cộng]{.idx} cộng các cơ hội của những biến cố loại trừ nhau, một trong số đó sẽ xảy ra. Cùng nhau chúng dựng lại tỉ lệ ba trên một từ những lần rút một-trong-hai đơn lẻ làm nên mỗi hạt, và vươn qua các gene độc lập để cho khuôn mẫu 9 : 3 : 3 : 1 (@sec:two-rules-of-chance). Bản thân ý niệm về một xác suất đến từ Toán 3.0, Tập S21.

Một tỉ lệ trở nên kiểm định được một khi bạn biến nó thành số lượng kì vọng (@def:expected-number). Số lượng kì vọng của một lớp là tổng số nhân với phân số mà tỉ lệ cho lớp đó, $E = N \times p$. Nó hầu như không bao giờ là một số nguyên, vì nó là một trung bình dài hạn, không phải một số đếm bạn phải thấy (@sec:expected-numbers).

Một gia đình nhỏ là một phép kiểm định tồi cho một tỉ lệ, vì phân phối nhị thức trải số đếm của nó rộng (@def:binomial-distribution). Cơ hội của $k$ cá thể thuộc một dạng trong một gia đình $n$ là $\binom{n}{k} p^{k}(1-p)^{n-k}$, với trung bình $np$. Độ trải, đo như một phần chia của tổng số, co lại khi số đếm lớn lên, đó là lí do một số đếm lớn kiểm định một tỉ lệ với sức mạnh hơn (@sec:counting-a-family).

Phép kiểm định chi bình phương cân cả một số đếm với một tỉ lệ (@def:null-hypothesis, @def:goodness-of-fit). Hãy phát biểu giả thuyết không, rằng đời con theo tỉ lệ và mọi khoảng chênh là cơ hội. Tính $\chi^{2} = \sum (O - E)^{2}/E$, và tìm bậc tự do, ít hơn số lớp một đơn vị (@def:degrees-of-freedom). Rồi so sánh chi bình phương với giá trị tới hạn mà cơ hội chỉ vượt qua một lần trong hai mươi. Hạt trơn và nhăn của Mendel cho một chi bình phương 0,26 trên một bậc tự do, xa dưới 3,84, nên số đếm hợp. Phép lai bốn lớp của ông cho 0,47 trên ba bậc tự do, xa dưới 7,81, nên số đếm đó cũng hợp (@sec:when-does-a-count-fit, @sec:degrees-of-freedom-and-a-critical-value). Một số đếm vượt qua thì không được chứng minh; nó chỉ là không bị bác bỏ.

Một sự khớp có thể quá tốt cũng như quá tồi (@sec:fishers-claim). Một tỉ lệ đúng cho một chi bình phương gần bậc tự do của nó, không phải gần không, nên các số đếm trung thực nên trải quanh một tỉ lệ, chứ không hội tụ về nó. Năm 1936 Fisher cho thấy các số đếm của Mendel, gộp lại, ôm các tỉ lệ của chúng chặt hơn mức cơ hội cho phép, một sự khớp gần như thế này nảy sinh khoảng 7 lần trong 100,000 [@fisher1936]. Sự thật thống kê được đồng thuận; nguyên nhân của nó, dù là thiên lệch trong phân loại những cây khả nghi, một người giúp việc biết các con số, hay báo cáo chọn lọc, vẫn còn đang tranh cãi, vì những bản ghi gốc đã mất [@franklin2008]. Các tỉ lệ của Mendel là đúng. Bài học lâu dài là bằng chứng tốt hợp với một lí thuyết nhưng không nên hợp quá tốt.

Cơ hội tác động ở mọi thang bậc của một phép lai, và một số đếm nghĩa khác nhau ở mỗi thang bậc. Một hạt không mang tỉ lệ nào, và một gia đình nhỏ chỉ mang một manh mối nhiễu. Một thí nghiệm lớn đưa ra một khẳng định kiểm định được, và một thân thí nghiệm kiểm tra chính việc đếm (@sec:chance-and-evidence-across-scales). Cũng hãy đề phòng những sai lầm mà phép kiểm định mời gọi: mong đợi một tỉ lệ chính xác, đọc sự bác bỏ như một bằng chứng, hoặc đọc con số chi bình phương như cơ hội để tỉ lệ đúng (@sec:chance-and-evidence-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| quy tắc nhân | @sec:two-rules-of-chance |
| quy tắc cộng | @sec:two-rules-of-chance |
| số lượng kì vọng | @sec:expected-numbers |
| phân phối nhị thức | @sec:counting-a-family |
| giả thuyết không | @sec:when-does-a-count-fit |
| mức độ phù hợp | @sec:when-does-a-count-fit |
| bậc tự do | @sec:degrees-of-freedom-and-a-critical-value |

## Nhớ lại

::: check chk:g1-03-recall
1. Hãy phát biểu quy tắc nhân và quy tắc cộng, và nói quy tắc nào bạn dùng cho một kết cục cần hai điều độc lập cùng xảy ra với nhau.
2. Một phép lai được mong đợi cho một tỉ lệ 9 : 3 : 3 : 1 trong số 320 đời con. Hãy tính bốn số lượng kì vọng.
3. Vì sao một số lượng kì vọng như 34,75 được để ở dạng phân số chứ không làm tròn thành một số đếm nguyên?
4. Hãy viết cơ hội nhị thức của đúng $k$ cá thể thuộc một dạng trong một gia đình $n$, và cho số đếm trung bình.
5. Hãy phát biểu trong một câu giả thuyết không cho một phép kiểm định một phép lai ba trên một.
6. Hãy viết công thức chi bình phương, và nói bằng lời việc bình phương và việc chia cho $E$ mỗi cái làm gì.
7. Bạn tìm bậc tự do của một phép kiểm định độ khớp như thế nào, và chúng là bao nhiêu cho một phép lai bốn lớp?
8. Một chi bình phương 9,1 được tìm thấy trên ba bậc tự do. Dùng giá trị tới hạn 7,81, hãy cho phán quyết.
9. Tỉ lệ ba trên một của một phép lai một gene đến từ đâu? (Chương 2, Th27.)
10. Lần phân bào nào cho mỗi tế bào sinh dục một thành viên của mỗi cặp nhân tố, và bạn đã gặp nó ở tập nào? (Tập C1.)
:::
