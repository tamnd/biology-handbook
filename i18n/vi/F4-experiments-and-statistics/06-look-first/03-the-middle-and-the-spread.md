---
title: Phần giữa và độ trải
source: content/F4-experiments-and-statistics/06-look-first/03-the-middle-and-the-spread.md
source_hash: 351309aa
translator: agent:f4-ch06
reviewed_by: ""
---

Để vẽ một biểu đồ hộp, và để nói về một mẫu bằng con số, bạn cần hai ý: phần giữa nằm ở đâu và độ trải rộng bao nhiêu. Trung bình là một cách đo phần giữa, nhưng nó bị một giá trị xa đơn lẻ kéo đi, như bạn đã thấy khi một điểm lẻ kéo trung bình của một nhóm. Mục này dựng một cách đo phần giữa và một cách đo độ trải mà một giá trị xa đơn lẻ không kéo được, cả hai đọc khỏi dữ liệu đã sắp xếp bằng cách đếm thay vì cộng.

Hãy đặt các phép đo theo thứ tự từ nhỏ nhất đến lớn nhất. Cái ở giữa là trung vị.

::: definition def:f4-06-median (Trung vị)
Trung vị là giá trị ở giữa của một tập số đặt theo thứ tự. Khi số lượng là lẻ, nó là một giá trị duy nhất ở trung tâm. Khi số lượng là chẵn, nó là trung bình của hai giá trị ở trung tâm. Một nửa dữ liệu nằm ở hoặc dưới trung vị và một nửa nằm ở hoặc trên nó, nên một giá trị xa đơn lẻ không kéo nó được như nó kéo trung bình.
:::

Với năm con số 2, 4, 5, 7, 9 thì trung vị là 5, số thứ ba trong năm. Với bốn con số 3, 6, 8, 11 thì trung vị là trung bình của hai số ở trung tâm, 6 và 8, nên nó là 7. Để ý rằng đẩy số lớn nhất từ 9 lên 90 vẫn để trung vị của tập đầu ở 5, trong khi nó hẳn sẽ nâng trung bình lên nhiều. Sự vững ấy là vì sao trung vị là phần giữa được chọn khi dữ liệu có thể giữ một giá trị xa.

Độ trải là bề rộng của dữ liệu, và cách đo giản dị mà trung thực nhất của nó đến từ các tứ phân vị. Các tứ phân vị cắt dữ liệu đã sắp xếp thành bốn phần bằng nhau.

::: definition def:f4-06-quartiles (Các tứ phân vị)
Tứ phân vị dưới là trung vị của nửa dưới của dữ liệu, và tứ phân vị trên là trung vị của nửa trên. Khi số lượng là lẻ, hãy để chính trung vị ra ngoài cả hai nửa. Một phần tư dữ liệu nằm dưới tứ phân vị dưới, một phần tư nằm trên tứ phân vị trên, và nửa giữa nằm giữa hai cái.
:::

Lấy chín phép đo 2, 5, 6, 7, 8, 9, 10, 12, 14, đã theo thứ tự. Trung vị là giá trị thứ năm, 8. Nửa dưới là 2, 5, 6, 7, và trung vị của nó là trung bình của 6 và 7, tức 6.5, nên tứ phân vị dưới ở gần 5.5 một khi bạn đếm theo cách biểu đồ hộp đếm. Nửa trên là 9, 10, 12, 14, và trung vị của nó là trung bình của 10 và 12, tức 11, tứ phân vị trên. Số nhỏ nhất và lớn nhất khép lại thành một tóm tắt năm số.

::: definition def:f4-06-five-number-summary (Tóm tắt năm số)
Tóm tắt năm số của một tập số là giá trị nhỏ nhất, tứ phân vị dưới, trung vị, tứ phân vị trên và giá trị lớn nhất. Năm con số này cho phần giữa, độ trải của nửa giữa, và toàn tầm vươn của dữ liệu. Khoảng cách từ tứ phân vị dưới đến tứ phân vị trên là độ trải của nửa giữa, thường gọi là khoảng tứ phân vị, và nó là một cách đo độ trải mà một giá trị xa đơn lẻ không thổi phồng được.
:::

::: check chk:f4-06-find-summary
Tìm trung vị và hai tứ phân vị của bảy con số này: 4, 4, 6, 7, 9, 10, 15. Rồi cho độ trải của nửa giữa, khoảng cách từ tứ phân vị dưới đến tứ phân vị trên.
:::

Năm con số này là cái mà biểu đồ hộp của mục kế vẽ. Hộp vươn từ tứ phân vị dưới đến tứ phân vị trên, nên chiều cao của nó là độ trải của nửa giữa. Một đường ngang qua hộp đánh dấu trung vị. Hai râu vươn ra tới giá trị nhỏ nhất và lớn nhất không nằm xa. Với năm con số trong tay, biểu đồ là một bản vẽ ngắn bạn đọc được trong một cái liếc và phác được bằng tay.
