---
title: Biểu đồ hộp
source: content/F4-experiments-and-statistics/06-look-first/04-the-box-plot.md
source_hash: 84b01c7f
translator: agent:f4-ch06
reviewed_by: ""
---

Biểu đồ hộp vẽ tóm tắt năm số thành một bức tranh nhỏ. Nó được Tukey dựng nên như một cách cho thấy hình dạng của một mẫu chỉ một cái liếc, mà không vẽ từng điểm, nên nó đứng vững khi mẫu lớn lên thành hàng trăm [@tukey1977]. Một khi bạn đọc được một biểu đồ hộp, bạn thu nhận được phần giữa, độ trải và tầm vươn của một nhóm từ một bản vẽ bằng con tem, và bạn đặt được nhiều nhóm cạnh nhau rồi so chúng trong một khoảnh khắc.

@fig:f4-06-box-plot gọi tên mọi phần. Hộp chạy từ tứ phân vị dưới đến tứ phân vị trên, nên nó giữ nửa giữa của dữ liệu, và chiều cao của nó là độ trải của nửa giữa ấy. Đường ngang qua hộp là trung vị. Một râu vươn xuống từ hộp đến giá trị nhỏ nhất không nằm xa, và một râu vươn lên đến giá trị lớn nhất như vậy, mỗi cái kết thúc bằng một nắp ngắn. Một giá trị nằm hẳn ngoài các râu được vẽ thành điểm của riêng nó, nên nó không trốn được.

::: figure fig:f4-06-box-plot {fig=f4-06-box-plot width=0.85 alt="Một biểu đồ hộp với mọi phần được gọi tên, vẽ lên một thang giá trị từ không đến hai mươi. Một hộp chạy từ tứ phân vị dưới ở năm rưỡi đến tứ phân vị trên ở mười một, và một đường dày ngang qua hộp ở tám đánh dấu trung vị. Một râu mảnh chạy xuống từ hộp đến giá trị nhỏ nhất trong tầm ở hai và lên đến giá trị lớn nhất trong tầm ở mười hai, mỗi cái kết thúc bằng một nắp ngắn. Một điểm nằm hẳn trên nắp trên, ở hai mươi, mang nhãn một giá trị xa. Bên phải, chín phép đo đó được vẽ thành các điểm riêng để người đọc có thể khớp hộp với dữ liệu mà nó tóm tắt. Các nhãn trỏ tới tứ phân vị dưới, trung vị, tứ phân vị trên, các râu và giá trị xa."}
Các phần của một biểu đồ hộp, được gọi tên. Hộp là nửa giữa của dữ liệu, đường trong nó là trung vị, các râu vươn tới các đầu gần, và điểm đơn độc phía trên là một giá trị xa. Dữ liệu là chín phép đo của mục trước, với giá trị lớn nhất dời từ 14 ra 20. Chín phép đo đó nằm cạnh hộp thành các điểm, nên bạn khớp được bản vẽ với dữ liệu.
:::

::: definition def:f4-06-box-plot (Biểu đồ hộp)
Một biểu đồ hộp vẽ tóm tắt năm số của một nhóm. Hộp trải từ tứ phân vị dưới đến tứ phân vị trên, một đường trong hộp đánh dấu trung vị, và hai râu vươn ra tới giá trị nhỏ nhất và lớn nhất không nằm xa. Một giá trị nằm hẳn ngoài một râu được vẽ thành điểm riêng và gọi là một giá trị xa. Biểu đồ cho thấy phần giữa, độ trải của nửa giữa, và tầm vươn của dữ liệu, tất cả trong một bản vẽ nhỏ.
:::

Hãy đọc một biểu đồ hộp từng phần một. Đường trong hộp nói cho bạn phần giữa. Chiều cao của hộp nói cho bạn nửa giữa chặt hay rộng: một hộp thấp nghĩa là nửa giữa chụm, một hộp cao nghĩa là nó trải. Các râu nói cho bạn khối lớn dữ liệu vươn xa bao nhiêu. Một điểm đơn độc ngoài một râu nói cho bạn một giá trị nằm tách khỏi phần còn lại, đó là một dấu hiệu để quay lại kiểm tra phép đo ấy trước khi tin bất cứ tóm tắt nào của nhóm.

Biểu đồ hộp còn cho thấy một hình dạng lệch, điều mà một trung bình và thanh sai số không làm được. Nếu đường trung vị nằm thấp trong hộp và râu trên dài, dữ liệu có một đuôi dài vươn lên, và vài giá trị cao đang kéo trung bình lên trên trung vị. Nếu đường nằm cao và râu dưới dài, đuôi vươn xuống. Một biểu đồ hộp có trung vị ở trung tâm và các râu dài bằng nhau là một dấu hiệu của một nhóm đều ở cả hai bên.

::: check chk:f4-06-read-box
Một biểu đồ hộp của diện tích lá có một hộp thấp ngắn trên thang, một đường trung vị gần đáy hộp ấy, một râu dưới ngắn và một râu trên dài, với hai điểm riêng nằm xa phía trên. Hãy mô tả hình dạng của các diện tích lá này bằng lời, và nói trung bình diện tích có khả năng nằm trên hay dưới trung vị.
:::

Một cảnh báo giữ biểu đồ ở đúng chỗ của nó. Một biểu đồ hộp bỏ các điểm đơn lẻ, nên một mẫu năm thì vẽ từng điểm còn hơn, như ở @sec:show-every-point, nơi hộp hẳn sẽ giấu nhiều hơn là cho thấy. Biểu đồ hộp đáng công của nó khi các điểm quá nhiều để vẽ, và nó trả công bạn nhiều nhất khi bạn xếp nhiều nhóm trên một thang và đọc các trung vị, các hộp cùng các giá trị xa của chúng với nhau.
