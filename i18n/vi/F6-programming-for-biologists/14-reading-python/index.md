---
title: Đọc Python
source: content/F6-programming-for-biologists/14-reading-python/index.md
source_hash: "ee6f6f93"
translator: agent:f6-ch14
reviewed_by: ""
---

::: figure fig:f6-14-opening-plate {fig=f6-14-opening-plate width=1 alt="Một con chim cánh cụt ngồi trong một chiếc túi vải treo ở một cân lò xo, dưới ba cây cọc. Bên cạnh là một trang có ba khung chương trình mang các số 1, 3 và 4. Chúng giữ ba số đọc, trừ đi 150, và in ra số trung bình, 3450.0 g."}
Một con chim cánh cụt trên cân, và trang sổ của một người lạ. Trang này trừ khối lượng chiếc túi khỏi ba số đọc rồi in ra một số trung bình. Các số đọc và chiếc túi là một ví dụ với những con số bịa ra, dựng trên ba khối lượng đầu tiên của bảng chim cánh cụt [@horst2020].
:::

Bạn tìm thấy một tệp trên trang mạng của một nghiên cứu. Nó dài một trang. Ai đó đã cân ba con chim cánh cụt Adélie (*Pygoscelis adeliae*) trong một chiếc túi treo ở cân lò xo, như người ta vẫn làm trên các đảo chim cánh cụt [@gorman2014]. Sau đó họ trừ khối lượng chiếc túi khỏi mỗi số đọc và in ra số trung bình, `3450.0 g`.

Trang trông gọn gàng. Có ba mẩu chương trình ngắn, và dưới mẩu cuối là câu trả lời. Dòng nào cũng đúng. Không thiếu dòng nào. Vậy mà con số lại sai. Nếu bạn gõ chính những dòng ấy vào máy tính và chạy chúng từ trên xuống dưới, bạn được một số trung bình khác.

Dấu vết duy nhất của lỗi nằm ở lề. Ba mẩu mang các số 1, 3 và 4. Số 2 ở đâu?

Trang được viết bằng Python, một ngôn ngữ bạn chưa học. Bạn không cần biết viết nó mới tìm ra lỗi. Từ Go, bạn đã biết vòng lặp, hàm, danh sách và bảng, và một phần lớn của Python là chính những thứ ấy trong bộ quần áo khác. Chương này dạy bạn đọc Python, chạy những gì người khác đã viết, và đổi một dòng trong đó mà không sợ.

## Mục tiêu

Sau chương này bạn có thể:

- nói cái gì đứng trên trang của một cuốn sổ tay tính toán, và cái gì Python đang chạy giữ trong bộ nhớ;
- đọc một hàm Python có vòng lặp, và tìm ra dòng mà một thông báo lỗi của Python chỉ tới;
- đi theo một phép tính làm trên cả một cột cùng lúc;
- đọc phép phân tích chim cánh cụt bằng Python và tìm trong đó từng bước của chương trình Go của bạn;
- nhìn các con số ở lề mà nhận ra các ô đã chạy sai thứ tự, và nói những con số này không cho thấy điều gì;
- chạy lại một cuốn sổ từ đầu, và sửa một chỗ nhỏ có kèm kiểm thử.

## Bạn đã sẵn sàng chưa?

Bốn câu hỏi này nhìn lại các chương trước. Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-14-ready
1. `gcFraction("ATGCGC")` cho gì, và hàm này làm gì với một văn bản trống? (Chương 4, Hàm.)
2. `masses` là một *slice* có ba giá trị. Chỗ cuối cùng của nó mang số mấy? (Chương 5, Nhiều thứ cùng lúc.)
3. Vòng lặp `for _, mass := range masses` làm gì? (Chương 5, Nhiều thứ cùng lúc.)
4. Bốn con chim cánh cụt có khối lượng 3 750 g, 3 800 g, 3 250 g và NA. Trung bình là bao nhiêu, và bạn chia cho số nào? (Chương 7, Tệp và bảng.)
:::

## Bản đồ của chương

@fig:f6-14-chapter-map cho thấy con đường, từ một trang bạn chưa thể tin đến một con số bạn dùng được.

::: figure fig:f6-14-chapter-map {fig=f6-14-chapter-map width=1 alt="Một con đường có sáu trạm được đánh số: một trang có các khung, các dấu hiệu của Go và Python đặt cạnh nhau, một cột có mũi tên sang cột thứ hai, một con chim cánh cụt cạnh một bảng, ba khung mang số 1, 3 và 2, và một tờ giấy có dấu tích."}
Sáu trạm, mỗi mục một trạm, từ @sec:a-notebook-from-a-stranger đến @sec:trust-a-notebook-after-a-test.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Nhìn lại hình mở đầu. Các mẩu mang số 1, 3 và 4, và số trung bình là `3450.0 g`. Người viết đã làm gì giữa 1 và 3? Số trung bình đáng ra phải là bao nhiêu?
2. Một nghiên cứu lấy hàng trăm nghìn trang như thế từ trên mạng và để máy chạy lại từng trang, từ trên xuống dưới. Trong 100 trang, có bao nhiêu trang cho lại đúng kết quả đã nằm trên trang?

@sec:cells-run-out-of-order trả lời cả hai câu.
