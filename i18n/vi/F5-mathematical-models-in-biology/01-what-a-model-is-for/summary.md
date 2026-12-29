---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/summary.md
source_hash: "942b84a9"
translator: agent:f5-ch01
reviewed_by: ""
---

@fig:f5-01-summary đặt cả chương lên một trang.

::: figure fig:f5-01-summary {fig=f5-01-summary width=1 alt="Một vòng gồm sáu trạm: câu hỏi, câu chuyện, ô và mũi tên, quy tắc, chạy, so với thế giới. Từ trạm so sánh, một mũi tên tên là sửa dẫn trở về ô và mũi tên. Ở giữa là các chữ mô tả, dự đoán, giải thích."}
Một mô hình được làm ra như thế nào. Phần lớn con đường là một vòng tròn, và bạn đi quanh nó hơn một lần.
:::

Tấm bản đồ trên tường giúp người đi tàu hỏi đổi tàu ở đâu, và nó đánh lừa người hỏi đường nào ngắn hơn (@ev:f5-01-paddington). Một mô hình toán học cũng là một tấm bản đồ như thế, làm bằng các đại lượng và quy tắc cho một câu hỏi (@def:f5-01-mathematical-model). Mọi mô hình đều sai, nên hãy hỏi điều gì sai *một cách quan trọng* (@sec:a-wrong-map-that-works).

Một câu chuyện trở thành hình vẽ trong năm bước (@mech:f5-01-story-to-boxes). Dọc theo mũi tên liền có thứ gì đó đi từ ô này sang ô khác. Một mũi tên đứt nét có dấu nói rằng một đại lượng tác động lên một dòng. Các con số trong ô là các biến trạng thái: tất cả những gì bạn phải biết để đi tiếp (@def:f5-01-state-variable).

Trên tàu, số ca mới mỗi ngày là $\beta S I/N$ và số người khỏi là $\gamma I$ (@mod:f5-01-ship). Các tham số $\beta$ và $\gamma$ giữ nguyên trong khi mô hình chạy (@def:f5-01-model-parameter). Với các bước nhỏ, quy tắc trở thành ba tốc độ thay đổi, mỗi ô một tốc độ (@eq:f5-01-ship-rates).

Mỗi mũi tên là một giả định, và mỗi mũi tên vắng mặt cũng thế (@def:f5-01-model-assumption). Cho sức bảo vệ phai đi, và trận dịch dừng ở 10 người bệnh thay vì kết thúc (@ex:f5-01-where-it-settles). Một giả định có quan trọng hay không là tuỳ câu hỏi (@sec:each-arrow-is-an-assumption).

Quy tắc của Dolbear mô tả dế kêu nhanh chừng nào, và nó dự đoán được nhiệt độ. Ở một khu vườn khác, dạng của nó vẫn đúng còn các con số thì không (@ev:f5-01-crickets). Quy tắc ấy không giải thích gì, và nó nói nhảm ở ngoài khoảng dữ liệu của nó (@sec:crickets-that-tell-the-temperature).

Số người bệnh chỉ tăng khi $S > \gamma N/\beta$, trên tàu là 50 (@prop:f5-01-turning-point). Vậy một trận dịch có thể dừng khi nhiều người chưa hề mắc. Mô hình cho thấy lí do ấy là *đủ*. Nó *đã là* lí do hay không thì cần một phép đo ở chỗ hai lời giải thích khác nhau (@sec:why-the-cold-stops).

Một hình phác, một bảng và một quy tắc của cùng một câu chuyện trả lời những câu hỏi khác nhau (@lab:f5-01-one-story-three-models), và bây giờ bạn có cả ba của riêng mình (@sec:your-own-model). Cùng một hình vẽ dùng được cho một kênh và cho một khu rừng, chừng nào các giả định còn đúng (@sec:boxes-across-scales). Phần lớn các ý nghĩ sai là lấy cách dùng này của mô hình làm cách dùng khác (@sec:wrong-ideas-about-models).

## Thuật ngữ mới

| Thuật ngữ | Phần |
| --- | --- |
| mô hình toán học | @sec:a-wrong-map-that-works |
| biến trạng thái | @sec:boxes-and-arrows-for-a-ship |
| tham số của mô hình | @sec:four-days-by-hand |
| giả định của mô hình | @sec:each-arrow-is-an-assumption |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $S$, $I$, $R$ | số người còn có thể mắc bệnh, đang mắc, đã khỏi | 1 | @sec:boxes-and-arrows-for-a-ship |
| $N$ | số người trong tất cả các ô của mô hình | 1 | @sec:four-days-by-hand |
| $t$, $\Delta t$ | thời gian, độ dài của một bước | ngày | @sec:four-days-by-hand |
| $\beta$ | tốc độ lây | 1/ngày | @sec:four-days-by-hand |
| $\gamma$ | tốc độ khỏi | 1/ngày | @sec:four-days-by-hand |
| $\omega$ | tốc độ mất sức bảo vệ | 1/ngày | @sec:each-arrow-is-an-assumption |
| $C$ | số tiếng kêu trong một phút | 1 | @sec:crickets-that-tell-the-temperature |
| $T$ | nhiệt độ không khí | °C | @sec:crickets-that-tell-the-temperature |

## Nhớ lại

Gấp sách lại và trả lời trên giấy. Ba câu hỏi cuối quay lại các tập trước.

::: check chk:f5-01-recall
1. Tấm bản đồ trên tường giữ lại gì, và đánh mất gì?
2. Ba phần của một mô hình toán học là gì?
3. Vẽ con tàu với các ô, hai mũi tên liền và mũi tên đứt nét của nó.
4. Bạn phân biệt biến trạng thái với tham số bằng cách nào?
5. Thừa số $S/N$ làm gì trong quy tắc cho số ca mới?
6. Vì sao số người bệnh bắt đầu giảm khi còn nhiều người có thể mắc cảm?
7. Một mô hình dự đoán khác một mô hình giải thích ở chỗ nào? Hãy cho mỗi loại một ví dụ.
8. Tập F1, Tăng trưởng: một vi khuẩn cứ 20 phút nhân đôi một lần. Vì sao một bình vi khuẩn không theo quy tắc ấy suốt hai ngày?
9. Tập F1, Mặt sau phong bì: bạn cho một ước tính bằng một giá trị thấp và một giá trị cao. Từ hai giá trị ấy, bạn tìm một giá trị giữa bằng cách nào?
10. Tập F1, Những chữ số trung thực: máy tính hiện 86,24256 người. Với con tàu, bạn viết bao nhiêu chữ số, và vì sao?
:::
