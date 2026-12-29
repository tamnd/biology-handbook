---
title: Tóm tắt
source: content/F6-programming-for-biologists/08-sequences/summary.md
source_hash: "a675d615"
translator: agent:f6-ch08
reviewed_by: ""
---

- Một trình tự là một văn bản gồm các chữ cái A, C, G và T, viết từ 5' đến 3'. Định dạng FASTA đặt một dòng có dấu `>` và một cái tên trước các chữ cái. Hãy nối các dòng trước đã, rồi so độ dài với một độ dài đã biết (@sec:a-genome-in-a-text-file).
- Khi đếm theo từng cửa sổ, tỉ lệ G và C của phage lambda ở bên trái cao hơn 55 phần trăm và ở bên phải thấp hơn 50 phần trăm (@sec:the-letters-of-lambda-counted).
- Mạch kia là trình tự bổ sung đảo ngược: đổi mỗi chữ cái lấy chữ cặp đôi của nó rồi quay ngược cả hàng. Làm hai lần thì về chỗ ban đầu. Hãy kiểm thử chương trình cả với một đáp án biết trước (@sec:the-other-strand-by-program).
- Một mạch được đọc theo từng nhóm ba, trong một trong ba khung, và mạch kia có thêm ba khung nữa. Bảng codon là một map từ 64 codon đến 21 ý nghĩa. Vì thế bạn đi được từ DNA đến protein mà không phải phân vân, còn chiều ngược lại thì không (@sec:three-letters-at-a-time).
- Một khung đọc mở bắt đầu bằng ATG và chạy đến codon dừng đầu tiên trong cùng khung. Phage có 67 khung với 100 codon trở lên, và 46 khung trong số đó kết thúc tại codon dừng của một gene đã biết (@sec:open-frames-in-a-virus).
- Các chữ cái bị xáo trộn cho thấy ngẫu nhiên làm được gì: trung bình khoảng 10 khung có từ 100 codon trở lên. Phần còn lại không nhất thiết là gene (@sec:frames-by-chance).

@fig:f6-08-summary gom cả chương vào một hình.

::: figure fig:f6-08-summary {fig=f6-08-summary width=1 alt="Một tờ giấy đầy chữ cái dẫn đến hai hàng chữ cái có hai mũi tên ngược chiều, rồi đến một hàng có dấu ngoặc cho từng nhóm ba. Ở góc dưới bên phải, sáu đường kẻ mang các ô đậm và ô trắng, và bên cạnh chúng một con xúc xắc tượng trưng cho văn bản bị xáo trộn. Ở góc dưới bên trái, một dấu hỏi đứng cạnh một chuỗi hạt, một cái bóng và một con xúc xắc."}
Hãy kể lại câu chuyện bằng lời của bạn: một văn bản, hai mạch, sáu cách đọc, một danh sách ứng viên, và ba lời giải thích cho mỗi ứng viên.
:::

Giờ bạn có thể cho chương trình của tập này một phần mới: nó đọc một hệ gene từ một tệp và liệt kê các khung mở của cả hai mạch.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| trình tự dưới dạng văn bản | @sec:a-genome-in-a-text-file |
| tin sinh học | @sec:a-genome-in-a-text-file |
| định dạng FASTA | @sec:a-genome-in-a-text-file |
| trình tự bổ sung đảo ngược | @sec:the-other-strand-by-program |
| khung đọc | @sec:three-letters-at-a-time |
| khung đọc mở | @sec:open-frames-in-a-virus |

## Kí hiệu

| Kí hiệu | Ý nghĩa |
| --- | --- |
| $L$ | độ dài của một trình tự, tính bằng chữ cái |

## Nhớ lại

Những câu hỏi này quay lại các chương trước của tập này và Tập F4. Hãy trả lời theo trí nhớ.

::: check chk:f6-08-recall
1. Văn bản `s` có năm chữ cái. Điều gì xảy ra khi chương trình đòi `s[5]`, và chữ cái cuối cùng có chỉ số nào? (Chương 3.)
2. Ở đầu một vòng lặp, `i < len(s)` và `i <= len(s)` khác nhau thế nào? (Chương 3.)
3. Vì sao một hàm không trả lời được lại trả về một giá trị lỗi, chứ không phải số 0? (Chương 4.)
4. Hai slice được cắt ra từ cùng một hàng ô. Bạn ghi vào slice thứ nhất. Điều gì có thể xảy ra với slice thứ hai? (Chương 5.)
5. Trong `v, ok := table["ATG"]`, tên thứ hai nhận được gì? (Chương 5.)
6. Chương trình vượt qua một bài kiểm thử. Điều đó cho thấy gì về chương trình, và không cho thấy gì? (Chương 6.)
7. `defer file.Close()` dùng để làm gì, và khi nào nó có tác dụng? (Chương 7.)
8. Một chương trình làm sạch một bảng bỏ đi ba hàng. Nó nên để lại những gì? (Chương 7.)
9. Khi bạn xáo trộn các nhãn của một thí nghiệm, điều gì giữ nguyên và điều gì bị phá huỷ? (Tập F4.)
10. Bạn thử nhiều chỗ rồi báo cáo dãy liên tiếp dài nhất tìm thấy. Vì sao bạn phải đếm xem mình đã thử bao nhiêu chỗ? (Tập F4.)
:::
